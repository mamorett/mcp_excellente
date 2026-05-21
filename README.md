# mcp-spreadsheet-json

An MCP (Model Context Protocol) server that converts spreadsheets (CSV, XLSX, XLS) into structured JSON. It enables LLMs to inspect spreadsheets, infer schemas, transform rows into nested JSON structures using mappings or sandboxed Jinja2 templates, validate results against JSON schemas, and write output files.

---

## Features

- **Format Support**: Seamlessly reads `.csv`, `.xlsx`, and `.xls` files.
- **Data Normalization**: Trims whitespace, cleans unicode whitespace characters, and maps `NaN`/`NaT` nulls to `None` while preserving numeric and boolean types.
- **Nested JSON Mapping**: Transforms rows using dot-separated JSON paths (e.g. `"user.company.name"`). Supports setting constant values.
- **Sandboxed Jinja2 Templates**: Allows template-based formatting of row data securely within an `ImmutableSandboxedEnvironment` to prevent arbitrary code execution.
- **Validation**: Supports validating output structures against JSON Schema and Pydantic models.
- **Large File Handling**: Processes datasets sequentially in configurable chunk sizes to maintain a low memory footprint.
- **Installable Entrypoint**: Fully packaged for immediate client-side startup using `uvx`.

---

## Installation

### User (via `uvx`)
To run the server dynamically without manually cloning or compiling:
```bash
uvx --from git+https://github.com/mamorett/mcp_excellente mcp-spreadsheet-json
```

### Developer (Local Setup)
To set up a local development environment:
1. Clone the repository:
   ```bash
   git clone https://github.com/mamorett/mcp_excellente.git
   cd mcp_excellente
   ```
2. Create and activate a virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate
   ```
3. Install dependencies and the package in editable mode:
   ```bash
   uv pip install -e .
   ```
4. Run the automated test suite:
   ```bash
   uv run pytest tests/ -v
   ```

---

## MCP Client Configuration

Add the server to your MCP client configuration file (e.g. `claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "spreadsheet-json": {
      "command": "uvx",
      "args": [
        "--from",
        "git+https://github.com/mamorett/mcp_excellente",
        "mcp-spreadsheet-json"
      ]
    }
  }
}
```

---

## Tools Reference

The server exposes 6 core tools:

### 1. `read_spreadsheet`
Loads spreadsheet metadata and a small preview of the first few rows.
- **Parameters**:
  - `path` (str, required): Path to the spreadsheet file.
  - `sheet` (str, optional): The sheet name to load (for Excel files; defaults to the first sheet).
  - `header_row` (int, optional): The 0-indexed row number containing headers (default: `0`).
  - `preview_rows` (int, optional): Number of rows to return in the preview (default: `5`).

### 2. `preview_rows`
Returns a paginated subset of rows for data inspection.
- **Parameters**:
  - `path` (str, required): Path to the spreadsheet file.
  - `limit` (int, optional): Number of rows to return (default: `10`).
  - `offset` (int, optional): Number of rows to skip (default: `0`).
  - `sheet` (str, optional): Sheet name to load.

### 3. `infer_mapping`
FUZZY-matches spreadsheet column headers against a target JSON Schema to suggest a dot-notation mapping.
- **Parameters**:
  - `path` (str, required): Path to the spreadsheet file.
  - `target_schema` (dict, required): JSON Schema of the target object structure.
  - `sheet` (str, optional): Sheet name to load.

### 4. `transform_json`
Transforms spreadsheet rows sequentially into structured JSON using a mapping or Jinja2 template.
- **Parameters**:
  - `path` (str, required): Path to the spreadsheet.
  - `mapping` (dict, optional): Map of target dotted-paths to source columns or constants.
  - `template` (str, optional): Jinja2 template string that outputs a single row's JSON object.
  - `output_mode` (str, optional): Return as `"array"` (list of dicts) or `"object"` (dict of stringified indices to dicts). (default: `"array"`).
  - `sheet` (str, optional): Sheet name to load.
  - `chunk_size` (int, optional): Iteration chunk size (default: `100`).

### 5. `validate_json`
Validates a JSON object or array against a JSON Schema.
- **Parameters**:
  - `data` (dict or list, required): JSON data to validate.
  - `schema` (dict, required): JSON Schema to validate against.

### 6. `write_json`
Persists the final JSON data into a file.
- **Parameters**:
  - `data` (any, required): Serializable JSON object or list.
  - `output_path` (str, required): Destination filepath.
  - `pretty` (bool, optional): Pretty-print the output (default: `true`).

---

## Detailed Examples

Files for this walkthrough are located in the [examples](file:///gorgon/ia/mcp_excellente/examples/) directory.

### Example 1: Transform via Mapping
Given the input dataset [contacts.csv](file:///gorgon/ia/mcp_excellente/examples/input/contacts.csv):
```csv
Name,Email,Phone,Company
Alice,alice@example.com,555-0101,Acme
Bob,bob@example.com,555-0102,Globex
Carol,carol@example.com,,Initech
```

And the mapping configuration [contacts_mapping.json](file:///gorgon/ia/mcp_excellente/examples/mappings/contacts_mapping.json):
```json
{
  "user.name": "Name",
  "user.email": "Email",
  "user.phone": "Phone",
  "user.company.name": "Company"
}
```

Running `transform_json(path="examples/input/contacts.csv", mapping=...)` outputs the structured data:
```json
{
  "data": [
    {
      "user": {
        "name": "Alice",
        "email": "alice@example.com",
        "phone": "555-0101",
        "company": { "name": "Acme" }
      }
    },
    ...
  ]
}
```

### Example 2: Transform via Jinja2 Template
Alternatively, format rows using the Jinja2 template [contacts_template.j2](file:///gorgon/ia/mcp_excellente/templates/examples/contacts_template.j2):
```jinja
{
  "user": {
    "name": "{{ Name }}",
    "email": "{{ Email }}",
    "phone": {% if Phone %}"{{ Phone }}"{% else %}null{% endif %},
    "company": {
      "name": "{{ Company }}"
    }
  }
}
```
Running `transform_json` with this template produces the identical structured format.