import pathlib

def resolve_path(path: str) -> str:
    """Expand ~ and make absolute."""
    return str(pathlib.Path(path).expanduser().resolve())

def ensure_directory(path: str) -> None:
    """Create parent directories if they don't exist."""
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
