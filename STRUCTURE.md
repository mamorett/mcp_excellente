# Project Structure Map

This document describes the organization of the `mcp-spreadsheet-json` repository.

## 📦 1. Core Source Code (`mcp_spreadsheet_json/`)
This is the production Python package containing all logic for the MCP server.

*   `mcp_spreadsheet_json/`
    *   `__init__.py` - Package entry and metadata.
    *   `server.py` - FastMCP server initialization and tool registrations.
    *   `core/` - Core processing algorithms (independent of the MCP protocol):
        *   `chunking.py` - Sequential processing chunks for large files.
        *   `dataframe_loader.py` - File extension validation & spreadsheet loader.
        *   `json_builder.py` - Nested dict building using dot-separated paths.
        *   `mapping_engine.py` - Mapping applicator (interprets schema mapping & constants).
        *   `normalization.py` - Clean-up of strings, whitespaces, and NaNs.
        *   `path_utils.py` - Filepath resolvers and parent folder creators.
        *   `schema_validator.py` - JSON Schema & Pydantic validators.
        *   `template_engine.py` - Sandboxed Jinja2 template renderer.
    *   `tools/` - MCP tool schemas & wrapper handlers:
        *   `utils.py` - Standardized error/success formats and row-to-dict serializer.
        *   `read_spreadsheet.py` - Exposes `read_spreadsheet` tool (metadata & preview).
        *   `preview_rows.py` - Exposes `preview_rows` tool (paginated inspect).
        *   `infer_mapping.py` - Exposes `infer_mapping` tool (fuzzy column matching).
        *   `transform_json.py` - Exposes `transform_json` tool (executes transformation).
        *   `validate_json.py` - Exposes `validate_json` tool (schema verification).
        *   `write_json.py` - Exposes `write_json` tool (persists output to disk).

## 🧪 2. Testing (`tests/`)
Contains `pytest` automated tests that cover functionality of all core logic and MCP tools.

*   `tests/`
    *   `test_large_files.py` - Verifies chunking on larger datasets without high memory usage.
    *   `test_read_spreadsheet.py` - Tests CSV/XLSX loading and error handling.
    *   `test_template_engine.py` - Tests Jinja2 sandboxing and JSON rendering.
    *   `test_transform_json.py` - Tests flat/nested mappings, constants, and null preservation.
    *   `test_validation.py` - Tests validation with JSONSchema and Pydantic.

## 📖 3. Examples & Assets (`examples/`, `templates/`, `schemas/`)
Demonstrates how the project works and contains assets used for demonstration.

*   `examples/`
    *   `input/contacts.csv` - Example input dataset.
    *   `mappings/contacts_mapping.json` - Example JSON mapping.
    *   `output/contacts_output.json` - Expected structured output.
*   `templates/examples/contacts_template.j2` - Example Jinja2 template.
*   `schemas/examples/contacts_schema.json` - Example validation schema.

## ⚙️ 4. Project Configuration
Global files used for installation, package dependencies, and setup.

*   `pyproject.toml` - Declares project dependencies, metadata, and the console script (`mcp-spreadsheet-json = "mcp_spreadsheet_json.server:cli"`) for `uvx`.
*   `.env.example` - Example configuration variables (empty, as local runs do not require any).
*   `README.md` - Setup and client configuration instructions.
*   `LICENSE` - Open source license file.


