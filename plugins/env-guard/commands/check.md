---
description: Show what env-guard protects and how to test it.
---

Коротко поясни користувачу, що захищає плагін env-guard:

- читання й правки `.env`, `.env.local`, `.env.production` тощо (але не `.env.example`);
- правки згенерованого коду в `.nuxt/`, `.output/`, `.next/`, `dist/`, `build/`, `node_modules/`;
- команди Bash, що згадують `.env`.

Потім дай одну команду для ізольованої перевірки hook (очікуваний код виходу 2):

```bash
echo '{"tool_name":"Edit","tool_input":{"file_path":".env"}}' | python3 hooks/env_guard.py; echo "exit=$?"
```

Не виконуй жодних tool calls: це довідкова команда.
