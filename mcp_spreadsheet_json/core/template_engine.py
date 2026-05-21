import json
import jinja2.sandbox

def render_template(template: str, row: dict) -> dict:
    """Render a Jinja2 template within a sandboxed environment and parse it as JSON.

    Raises ValueError on template compilation/rendering errors or JSON parsing errors.
    """
    env = jinja2.sandbox.ImmutableSandboxedEnvironment()
    try:
        tmpl = env.from_string(template)
        rendered = tmpl.render(**row)
    except Exception as e:
        snippet = template[:200] + "..." if len(template) > 200 else template
        raise ValueError(f"Jinja2 template rendering failed: {e}. Template snippet: {snippet}")

    try:
        return json.loads(rendered)
    except json.JSONDecodeError as e:
        excerpt = rendered[:200] + "..." if len(rendered) > 200 else rendered
        raise ValueError(f"JSON parsing of rendered template failed: {e}. Rendered excerpt: {excerpt}")
