import argparse
import subprocess
import sys


def get_git_diff(staged=False) -> str:
    """Gets git diff and strips unchanged lines to save tokens."""
    cmd = ["git", "diff", "--unified=1"] # Only 1 line of context instead of default 3
    if staged:
        cmd.append("--staged")
        
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Error running git diff: {e.stderr}", file=sys.stderr)
        return ""

def main():
    parser = argparse.ArgumentParser(description="LLM-friendly git diff (token optimized).")
    parser.add_argument("--staged", action="store_true", help="Show staged changes")
    args = parser.parse_args()
    
    diff = get_git_diff(args.staged)
    if diff:
        print(diff)
    else:
        print("No changes found.", file=sys.stderr)

if __name__ == "__main__":
    main()
