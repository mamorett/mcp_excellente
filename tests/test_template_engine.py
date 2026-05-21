import pytest
from mcp_spreadsheet_json.core.template_engine import render_template

def test_valid_template_rendering():
    template = '{"name": "{{ Name }}", "score": {{ Score + 10 }}}'
    row = {"Name": "Bob", "Score": 80}
    result = render_template(template, row)
    assert result == {"name": "Bob", "score": 90}

def test_invalid_json_rendering():
    # Renders to {"name": Bob} which is invalid JSON (no quotes around string value Bob)
    template = '{"name": {{ Name }}}'
    row = {"Name": "Bob"}
    with pytest.raises(ValueError, match="JSON parsing of rendered template failed"):
        render_template(template, row)

def test_sandbox_safety():
    # Attempting to access double-underscore attributes or forbidden builtins in template
    dangerous_template = '{{ self.__dict__ }}'
    with pytest.raises(ValueError):
        render_template(dangerous_template, {})

    dangerous_template2 = '{{ range.__class__ }}'
    with pytest.raises(ValueError):
        render_template(dangerous_template2, {})
