import pytest
from mcp_spreadsheet_json.tools.transform_json import transform_json

def test_large_csv_processing(tmp_path):
    csv_file = tmp_path / "large.csv"
    
    # 10 000 rows plus header
    lines = ["ID,Value"]
    for i in range(10000):
        lines.append(f"{i},Val_{i}")
        
    csv_file.write_text("\n".join(lines), encoding="utf-8")

    mapping = {
        "id": "ID",
        "val": "Value"
    }
    
    # Transform with a chunk size of 500
    result = transform_json(str(csv_file), mapping=mapping, chunk_size=500)
    
    assert "data" in result
    data = result["data"]
    
    assert len(data) == 10000
    
    # Assert order is preserved and no duplicate values (by verifying individual keys)
    for idx, item in enumerate(data):
        assert item["id"] == idx
        assert item["val"] == f"Val_{idx}"
