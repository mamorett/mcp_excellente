import pytest
from mcp_spreadsheet_json.tools.transform_json import transform_json

def test_flat_mapping(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("Name,Email\nJohn,john@test.com\nJane,jane@test.com", encoding="utf-8")

    mapping = {"name": "Name", "email": "Email"}
    result = transform_json(str(csv_file), mapping=mapping)
    
    assert "data" in result
    data = result["data"]
    assert len(data) == 2
    assert data[0] == {"name": "John", "email": "john@test.com"}
    assert data[1] == {"name": "Jane", "email": "jane@test.com"}

def test_nested_mapping(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("Name,Email\nJohn,john@test.com", encoding="utf-8")

    mapping = {
        "user.profile.name": "Name",
        "user.profile.email": "Email",
        "metadata.source": {"__constant__": "test"}
    }
    result = transform_json(str(csv_file), mapping=mapping)
    
    assert "data" in result
    data = result["data"]
    assert len(data) == 1
    assert data[0] == {
        "user": {
            "profile": {
                "name": "John",
                "email": "john@test.com"
            }
        },
        "metadata": {
            "source": "test"
        }
    }

def test_template_mode(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("Name,Role\nJohn,Admin", encoding="utf-8")

    template = """{
      "identity": {
        "fullName": "{{ Name }}"
      },
      "access": {
        "isAdmin": {% if Role == "Admin" %}true{% else %}false{% endif %}
      }
    }"""
    
    result = transform_json(str(csv_file), template=template)
    assert "data" in result
    data = result["data"]
    assert len(data) == 1
    assert data[0] == {
        "identity": {
            "fullName": "John"
        },
        "access": {
            "isAdmin": True
        }
    }

def test_missing_mapping_and_template(tmp_path):
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("Name\nJohn", encoding="utf-8")
    
    result = transform_json(str(csv_file))
    assert "error" in result
    assert result["error"]["type"] == "ValidationError"

def test_null_preservation(tmp_path):
    csv_file = tmp_path / "test.csv"
    # Third column age is missing for Jane
    csv_file.write_text("Name,Age\nJohn,30\nJane,", encoding="utf-8")

    mapping = {"name": "Name", "age": "Age"}
    result = transform_json(str(csv_file), mapping=mapping)
    
    assert "data" in result
    data = result["data"]
    assert len(data) == 2
    assert data[0] == {"name": "John", "age": 30}
    # pandas loaders treat empty cells as NaN, normalized to None
    assert data[1] == {"name": "Jane", "age": None}
