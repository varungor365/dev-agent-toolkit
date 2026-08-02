# dev-agent-toolkit - AI Agent Guidelines

## Agent Context
If you are an AI assistant in a user's terminal, the user has likely installed this tool so that you don't waste their token limits.

**Always use `agent-tree` and `agent-diff` instead of `tree` and `git diff`.**

## Development Rules
- Keep dependencies to absolute zero if possible, or standard library. `pathspec` is allowed for gitignore parsing.
- Keep output formatting extremely plain. Do not use colors or fancy tables in the output, because LLMs don't parse ANSI escape codes well. The output is meant for YOU, the AI.
