
import os
import json
from pathlib import Path

# ==========================================
# CONFIG
# ==========================================

ROOT_DIR = "."
OUTPUT_FILE = "architecture_scan.json"

# Extensiones relevantes
TARGET_EXTENSIONS = {
    ".html",
    ".css",
    ".js",
    ".ts",
    ".jsx",
    ".tsx"
}

# Carpetas ignoradas
IGNORE_DIRS = {
    "node_modules",
    ".git",
    "dist",
    "build",
    ".next",
    "coverage",
    "__pycache__",
    ".vscode"
}

# Máximo de líneas por archivo
MAX_LINES = 250

# ==========================================
# HELPERS
# ==========================================

def safe_read(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        return "".join(lines[:MAX_LINES])

    except Exception as e:
        return f"ERROR_READING_FILE: {str(e)}"

# ==========================================
# SCAN
# ==========================================

architecture = {
    "project_root": str(Path(ROOT_DIR).resolve()),
    "folders": [],
    "files": []
}

for root, dirs, files in os.walk(ROOT_DIR):

    # Ignorar carpetas pesadas
    dirs[:] = [
        d for d in dirs
        if d not in IGNORE_DIRS
    ]

    relative_root = os.path.relpath(root, ROOT_DIR)

    architecture["folders"].append(relative_root)

    for file in files:

        ext = Path(file).suffix.lower()

        if ext not in TARGET_EXTENSIONS:
            continue

        full_path = os.path.join(root, file)

        relative_path = os.path.relpath(full_path, ROOT_DIR)

        content = safe_read(full_path)

        architecture["files"].append({
            "path": relative_path,
            "extension": ext,
            "preview": content
        })

# ==========================================
# SAVE JSON
# ==========================================

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(
        architecture,
        f,
        indent=2,
        ensure_ascii=False
    )

print(f"\n✅ Archivo generado: {OUTPUT_FILE}")
print("Pásame ese JSON y te daré el prompt definitivo.")

