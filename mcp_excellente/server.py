from fastmcp import FastMCP

from mcp_excellente.tools.read_spreadsheet import read_spreadsheet
from mcp_excellente.tools.preview_rows import preview_rows
from mcp_excellente.tools.infer_mapping import infer_mapping
from mcp_excellente.tools.transform_json import transform_json
from mcp_excellente.tools.validate_json import validate_json
from mcp_excellente.tools.write_json import write_json

mcp = FastMCP("spreadsheet-json")

mcp.tool()(read_spreadsheet)
mcp.tool()(preview_rows)
mcp.tool()(infer_mapping)
mcp.tool()(transform_json)
mcp.tool()(validate_json)
mcp.tool()(write_json)


def cli():
    mcp.run()


if __name__ == "__main__":
    cli()
