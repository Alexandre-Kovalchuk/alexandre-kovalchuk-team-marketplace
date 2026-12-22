#!/usr/bin/env python3
# PreToolUse hook плагіна env-guard.
# Read: блокує лише .env. Edit|Write|MultiEdit: блокує .env і згенерований код.
# Bash: блокує команди, що згадують .env (і запис, і читання світять секрети).
# exit 2 + stderr = заблокувати (текст бачить Claude); exit 0 = пропустити.
import json
import os
import re
import sys

GENERATED_DIRS = {".nuxt", ".output", ".next", "dist", "build", "node_modules"}
# .env, .env.local, .env.production — але не .env.example (його комітять як шаблон)
ENV_NAME = re.compile(r"^\.env(\.(?!example$)[\w.-]+)?$")
ENV_IN_COMMAND = re.compile(r"(^|[\s/'\"=<>(])\.env(\.(?!example\b)[\w.-]+)?($|[\s'\";|&)<>])")


def block(message, reason):
    print(f"BLOCKED: {message} (env-guard).", file=sys.stderr)
    print(f"Reason: {reason}", file=sys.stderr)
    sys.exit(2)


try:
    data = json.load(sys.stdin)
except (json.JSONDecodeError, ValueError):
    sys.exit(0)  # порожній чи зламаний вхід — не падаємо і не блокуємо
if not isinstance(data, dict):
    sys.exit(0)

tool = data.get("tool_name", "")
tool_input = data.get("tool_input") or {}
project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()

if tool in ("Read", "Edit", "Write", "MultiEdit"):
    path = tool_input.get("file_path", "")
    if not path:
        sys.exit(0)
    full = path if os.path.isabs(path) else os.path.join(project, path)
    rel = os.path.relpath(full, project)
    name = os.path.basename(rel)

    if ENV_NAME.match(name):
        verb = "reading" if tool == "Read" else "editing"
        block(f"{verb} {name} is not allowed",
              "env files hold secrets. Use .env.example and ask the user which variable to set.")
    if tool != "Read" and rel.split(os.sep)[0] in GENERATED_DIRS:
        block(f"{rel} is generated output",
              "it is rebuilt from source. Change the source files instead.")

elif tool == "Bash":
    if ENV_IN_COMMAND.search(tool_input.get("command", "")):
        block("shell commands that touch .env are not allowed",
              "env files hold secrets. Ask the user to change the file by hand.")

sys.exit(0)
