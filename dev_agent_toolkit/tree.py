import argparse
import os
from pathlib import Path

import pathspec


def get_ignore_spec(root_dir: Path) -> pathspec.PathSpec:
    lines = [
        ".git/",
        "node_modules/",
        "venv/",
        "env/",
        "__pycache__/",
        "dist/",
        "build/",
    ]
    
    gitignore_path = root_dir / ".gitignore"
    if gitignore_path.exists():
        with open(gitignore_path, "r", encoding="utf-8") as f:
            lines.extend(f.readlines())
            
    return pathspec.PathSpec.from_lines(pathspec.patterns.GitWildMatchPattern, lines)

def generate_tree(root_dir: str) -> str:
    root_path = Path(root_dir)
    spec = get_ignore_spec(root_path)
    
    tree_lines = []
    
    for root, dirs, files in os.walk(root_dir):
        rel_root = Path(root).relative_to(root_path)
        if str(rel_root) != "." and spec.match_file(str(rel_root) + "/"):
            dirs[:] = []
            continue
            
        dirs[:] = [d for d in dirs if not spec.match_file(str(rel_root / d) + "/")]
        dirs.sort()
        
        level = len(rel_root.parts)
        indent = "  " * level
        
        if str(rel_root) == ".":
            tree_lines.append(f"{root_path.name}/")
        else:
            tree_lines.append(f"{indent}{rel_root.name}/")
        
        sub_indent = "  " * (level + 1)
        for f in sorted(files):
            rel_file = rel_root / f
            if not spec.match_file(str(rel_file)):
                tree_lines.append(f"{sub_indent}{f}")
                
    return "\n".join(tree_lines)

def main():
    parser = argparse.ArgumentParser(description="LLM-friendly directory tree generator.")
    parser.add_argument("path", nargs="?", default=".", help="Directory to scan")
    args = parser.parse_args()
    
    if not Path(args.path).is_dir():
        print(f"Error: {args.path} is not a directory.")
        return
        
    print(generate_tree(args.path))

if __name__ == "__main__":
    main()
