from pathlib import Path

p = Path(__file__).parents[1].resolve()  # -> path to the project dir
SKIP_DIRS = {"venv", ".git", "__pycache__"}
OUTPUT_DIR = p / "output"  # the only place the agent may write to
MODEL = "qwen3-vl:8b"