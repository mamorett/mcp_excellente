import pytest
import pandas as pd
from mcp_spreadsheet_json.core.dataframe_loader import load_spreadsheet
from mcp_spreadsheet_json.tools.read_spreadsheet import read_spreadsheet

def test_csv_loading(tmp_path):
    csv_file = tmp_path / "test.csv"
    data = "Name,Email,Age\nAlice,alice@example.com,30\nBob,bob@example.com,25"
    csv_file.write_text(data, encoding="utf-8")

    df = load_spreadsheet(str(csv_file))
    assert list(df.columns) == ["Name", "Email", "Age"]
    assert len(df) == 2
    assert df.iloc[0]["Name"] == "Alice"
    assert df.iloc[1]["Age"] == 25

def test_xlsx_loading(tmp_path):
    xlsx_file = tmp_path / "test.xlsx"
    df_src = pd.DataFrame([
        {"Product": "Widget A", "Price": 10.99},
        {"Product": "Widget B", "Price": 15.49}
    ])
    df_src.to_excel(xlsx_file, index=False)

    df = load_spreadsheet(str(xlsx_file))
    assert list(df.columns) == ["Product", "Price"]
    assert len(df) == 2
    assert df.iloc[0]["Product"] == "Widget A"
    assert df.iloc[1]["Price"] == 15.49

def test_missing_file_error():
    with pytest.raises(FileNotFoundError):
        load_spreadsheet("nonexistent_file.csv")

def test_unsupported_extension_error(tmp_path):
    txt_file = tmp_path / "test.txt"
    txt_file.write_text("dummy", encoding="utf-8")
    with pytest.raises(ValueError, match="Unsupported file extension"):
        load_spreadsheet(str(txt_file))

def test_read_spreadsheet_tool(tmp_path):
    csv_file = tmp_path / "test.csv"
    data = "Col1,Col2\nVal1,Val2\nVal3,Val4"
    csv_file.write_text(data, encoding="utf-8")

    result = read_spreadsheet(str(csv_file), preview_rows=1)
    assert "columns" in result
    assert "row_count" in result
    assert "preview" in result
    assert result["columns"] == ["Col1", "Col2"]
    assert result["row_count"] == 2
    assert len(result["preview"]) == 1
    assert result["preview"][0] == {"Col1": "Val1", "Col2": "Val2"}
