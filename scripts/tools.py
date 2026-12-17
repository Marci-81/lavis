from pathlib import Path
from config import p, SKIP_DIRS


def _safe_path(relative_path: str) -> Path:
    """Resolve a path relative to the project root and make sure it stays inside it."""
    target = (p / relative_path).resolve()
    if target != p and p not in target.parents:
        raise ValueError(f"Access denied: '{relative_path}' is outside the project directory.")
    return target

def list_files(directory: str = "") -> str:
    """List every file in the project (or in a subdirectory), one relative path per line.
 
    Args:
        directory: Subdirectory relative to the project root, e.g. "sources/nagym". Empty means the whole project.
    """
    try:
        root = _safe_path(directory)
    except ValueError as e:
        return str(e)
    if not root.is_dir():
        return f"Not a directory: '{directory}'"
 
    files = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(p)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.is_file():
            files.append(rel.as_posix())
    return "\n".join(files) if files else "(no files found)"

def read_file(path: str, offset: int = 0, max_chars: int = 8000) -> str:
    """Read a file from the project. Works with text files (.md, .py, .html, .js, ...) and .pdf files.
 
    Long files are returned in chunks: call again with the given 'next offset' to continue.
 
    Args:
        path: File path relative to the project root, e.g. "sources/nagym/Vektor.md".
        offset: Character position to start reading from.
        max_chars: Maximum number of characters returned in one call.
    """
    try:
        file = _safe_path(path)
    except ValueError as e:
        return str(e)
    if not file.is_file():
        return f"File not found: '{path}'. Use list_files to see what exists."
 
    try:
        if file.suffix.lower() == ".pdf":
            from pypdf import PdfReader  # pip install pypdf
            text = "\n".join(f"[page {i}]\n{page.extract_text() or ''}"
                             for i, page in enumerate(PdfReader(file).pages, start=1))
        else:
            text = file.read_text(encoding="utf-8")
    except ImportError:
        return "Reading PDFs needs the 'pypdf' package (pip install pypdf)."
    except UnicodeDecodeError:
        return f"'{path}' is a binary file, it cannot be read as text."
    except Exception as e:
        return f"Could not read '{path}': {e}"
 
    chunk = text[offset:offset + max_chars]
    end = offset + len(chunk)
    header = f"[{path} | characters {offset}-{end} of {len(text)}]"
    if end < len(text):
        header += f" [next offset: {end}]"
    return f"{header}\n{chunk}"

def write_file(path: str, content: str) -> str:
    """Save a file into the output/ directory (for example an HTML illustration). An existing file with the same name is overwritten.
 
    Args:
        path: File path relative to the output/ directory, e.g. "eigenvector.html". Do not include "output/".
        content: The full text content of the file.
    """
    target = (OUTPUT_DIR / path).resolve()
    if OUTPUT_DIR.resolve() not in target.parents:
        return f"Access denied: '{path}' is outside the output directory."
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    except Exception as e:
        return f"Could not write '{path}': {e}"
    return f"Saved: output/{target.relative_to(OUTPUT_DIR.resolve()).as_posix()} ({len(content)} characters)"
 
toolset = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
}