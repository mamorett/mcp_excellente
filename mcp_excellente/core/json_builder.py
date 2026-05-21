from typing import Any

def set_nested_value(target: dict, path: str, value: Any) -> None:
    """Set a value in a nested dictionary using a dot-separated path.

    Mutates target in-place.
    Raises ValueError if path is empty or contains empty segments.
    Raises TypeError if an intermediate key is not a dictionary.
    """
    if not path:
        raise ValueError("Path cannot be empty")
    
    parts = path.split(".")
    for part in parts:
        if not part:
            raise ValueError(f"Path contains empty segment: {path}")
    
    current = target
    for i, part in enumerate(parts[:-1]):
        if part not in current:
            current[part] = {}
        elif not isinstance(current[part], dict):
            raise TypeError(f"Intermediate key '{part}' in path '{path}' is not a dict")
        current = current[part]
        
    current[parts[-1]] = value
