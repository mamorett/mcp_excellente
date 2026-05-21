import re
import difflib
from typing import Any, List, Dict
from mcp_spreadsheet_json.core.dataframe_loader import load_spreadsheet
from mcp_spreadsheet_json.core.path_utils import resolve_path
from mcp_spreadsheet_json.tools.utils import make_error

def normalize_string(s: str) -> str:
    """Normalize string for fuzzy matching: lowercase, strip, replace delimiters with space."""
    s = s.lower().strip()
    s = re.sub(r'[\s_\-]+', ' ', s)
    return s.strip()

def compute_similarity(s1: str, s2: str) -> float:
    """Compute string similarity ratio using difflib.SequenceMatcher."""
    n1 = normalize_string(s1)
    n2 = normalize_string(s2)
    if not n1 or not n2:
        return 0.0
    return difflib.SequenceMatcher(None, n1, n2).ratio()

def get_leaf_properties(schema: dict, current_path: str = "") -> List[str]:
    """Recursively traverse schema to find dotted paths of leaf properties."""
    if not isinstance(schema, dict):
        return []
    
    properties = schema.get("properties")
    if isinstance(properties, dict):
        paths = []
        for prop_name, prop_schema in properties.items():
            path = f"{current_path}.{prop_name}" if current_path else prop_name
            paths.extend(get_leaf_properties(prop_schema, path))
        return paths
    
    # Handle array of objects at top level
    if schema.get("type") == "array" and "items" in schema:
        items_schema = schema["items"]
        if isinstance(items_schema, dict):
            return get_leaf_properties(items_schema, current_path)
            
    if current_path:
        return [current_path]
    return []

def infer_mapping(
    path: str,
    target_schema: dict,
    sheet: str | None = None,
) -> dict:
    """Suggest column-to-field mapping based on fuzzy match scores.

    Returns mapping and overall average confidence score.
    """
    try:
        resolved = resolve_path(path)
        df = load_spreadsheet(resolved, sheet=sheet)
        columns = [str(c) for c in df.columns]
        
        leaf_paths = get_leaf_properties(target_schema)
        if not leaf_paths:
            return {"mapping": {}, "confidence": 0.0}
            
        mapping = {}
        total_score = 0.0
        
        for leaf_path in leaf_paths:
            best_col = None
            best_score = -1.0
            
            # Compare column name with full dotted path and its leaf name segment
            leaf_segment = leaf_path.split(".")[-1]
            
            for col in columns:
                score_full = compute_similarity(leaf_path, col)
                score_leaf = compute_similarity(leaf_segment, col)
                score = max(score_full, score_leaf)
                
                if score > best_score:
                    best_score = score
                    best_col = col
            
            if best_col is not None:
                mapping[leaf_path] = best_col
                total_score += max(0.0, best_score)
                
        confidence = total_score / len(leaf_paths) if leaf_paths else 0.0
        return {
            "mapping": mapping,
            "confidence": round(confidence, 4)
        }
    except Exception as e:
        return make_error(type(e).__name__, str(e))
