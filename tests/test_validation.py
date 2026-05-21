import pytest
from pydantic import BaseModel, EmailStr
from mcp_spreadsheet_json.tools.validate_json import validate_json
from mcp_spreadsheet_json.core.schema_validator import validate_with_pydantic

schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"},
        "age": {"type": "integer", "minimum": 0}
    },
    "required": ["name", "email"]
}

def test_valid_json_schema():
    data = {"name": "Alice", "email": "alice@example.com", "age": 30}
    result = validate_json(data, schema)
    assert result["valid"] is True
    assert result["errors"] == []

def test_invalid_json_schema():
    # missing required 'email', and 'age' is negative
    data = {"name": "Alice", "age": -5}
    result = validate_json(data, schema)
    assert result["valid"] is False
    assert len(result["errors"]) > 0
    
    paths = {err["path"] for err in result["errors"]}
    # 'age' should be invalid, and the missing 'email' is required (path is usually "$" or "" depending on jsonschema version)
    assert "age" in paths or "$" in paths

def test_empty_schema():
    data = {"any": "field"}
    result = validate_json(data, {})
    assert result["valid"] is True
    assert result["errors"] == []

class User(BaseModel):
    name: str
    age: int

def test_pydantic_validation_success():
    data = [{"name": "Alice", "age": 25}, {"name": "Bob", "age": 30}]
    errors = validate_with_pydantic(data, User)
    assert errors == []

def test_pydantic_validation_failure():
    # 'age' should be integer, but passing string that doesn't parse to int, or missing field
    data = [{"name": "Alice", "age": "not-a-number"}, {"name": "Bob"}]
    errors = validate_with_pydantic(data, User)
    assert len(errors) > 0
    paths = [err["path"] for err in errors]
    assert "age" in paths
