"""Replace machine-specific paths in the saved OUTPUTS of notebooks.

Run it after executing notebooks and before converting or committing them:

    python3 clean_output_paths.py 01_hydro_First_Inspection.ipynb ...

Code cells are never changed, only their outputs. A notebook names its data as
get(ENV, "MERA_EXAMPLES", "/path/to/simulations"). Where an output shows the value
that variable has now, the cleaner writes the default from the code instead, so
code and output agree. Run it with the same environment as the notebook. The JSON
layout of each file is kept, so a cleaned notebook shows only the real changes.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.expanduser("~")

ENV_DEFAULT = re.compile(r'get\(ENV, "(MERA_[A-Z0-9_]+)", "([^"]+)"\)')


def data_folders(notebook):
    """(value now, default in the code) for every MERA_* variable the notebook reads."""
    pairs = {}
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code":
            for name, default in ENV_DEFAULT.findall("".join(cell["source"])):
                value = os.environ.get(name, "").rstrip("/")
                if value.startswith("/") and value != default:
                    pairs[value] = default
    return pairs


def build_rules(folders):
    rules = []
    # longest folders first, so a sub-folder wins over its parent
    for folder, placeholder in sorted(folders.items(), key=lambda fp: -len(fp[0])):
        rules.append((re.escape(folder), placeholder))
    rules += [
        (re.escape(os.path.join(HERE, "tmp")) + "/", "/tmp/"),
        (r"/var/folders/[^/\s\"']+/[^/\s\"']+/T/", "/tmp/"),
        (r"(?<![\w/.~-])tmp/jl_", "/tmp/jl_"),
        # the released Mera, installed as a package: links lead to GitHub
        ("file://" + re.escape(HOME) + r"/\.julia/packages/Mera/\w+/", "https://github.com/ManuelBehrendt/Mera.jl/blob/master/"),
        (re.escape(HOME) + r"(?=/\.julia/)", "~"),
        # a Mera checkout, also a worktree of it, is shown as ~/code-github/Mera.jl
        ("(?:" + re.escape(HOME) + r"|~)/[\w.-]+/Mera\.jl(?:-docs|/\.[\w-]+/worktrees/[\w.-]+)?(?=/)",
         "~/code-github/Mera.jl"),
        ("\x00", ""),
        (re.escape(HERE), "/path/to/project"),
    ]
    return [(re.compile(pattern), replacement) for pattern, replacement in rules]


def clean(value, rules):
    if isinstance(value, str):
        for pattern, replacement in rules:
            value = pattern.sub(replacement, value)
        return value
    if isinstance(value, list):
        return [clean(v, rules) for v in value]
    if isinstance(value, dict):
        return {k: clean(v, rules) for k, v in value.items()}
    return value


def clean_notebook(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    notebook = json.loads(raw)
    rules = build_rules(data_folders(notebook))
    changed = 0
    for cell in notebook["cells"]:
        if "outputs" in cell:
            new = clean(cell["outputs"], rules)
            if new != cell["outputs"]:
                cell["outputs"] = new
                changed += 1
    if changed:
        ascii_only = all(ord(ch) < 128 for ch in raw)
        with open(path, "w", encoding="utf-8") as f:
            f.write(json.dumps(notebook, indent=1, ensure_ascii=ascii_only) + "\n")
    print(f"{path}: {changed} cells cleaned")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        clean_notebook(p)
