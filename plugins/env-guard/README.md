# env-guard

PreToolUse hook, який не дає Claude читати чи редагувати `.env` і правити згенерований код.

- Команда: `/env-guard:check` — що саме захищено і як це перевірити.
- Hooks: `PreToolUse` на `Read|Edit|Write|MultiEdit` і окремо на `Bash`.
- Потрібен `python3` у PATH.
