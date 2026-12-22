# alexandre-kovalchuk-team-marketplace

## Що це
Командний маркетплейс плагінів для Claude Code. Тут лежать плагіни, які ми використовуємо в кількох проєктах, з версіями за semver і CI-перевіркою кожного маніфесту.

## Як додати у Claude Code
```
/plugin marketplace add Alexandre-Kovalchuk/alexandre-kovalchuk-team-marketplace
/plugin install env-guard@alexandre-kovalchuk-team-marketplace
```
Оновити список плагінів: `/plugin marketplace update alexandre-kovalchuk-team-marketplace`.

## Список плагінів
| Плагін | Версія | Що робить |
|---|---|---|
| `env-guard` | 1.0.0 | Блокує читання й правки `.env` та правки згенерованого коду. Команда `/env-guard:check`. |

## Супровідники
Alexandre Kovalchuk Team (GitHub: @Alexandre-Kovalchuk).

## Як контриб'ютити
1. Створи гілку, додай плагін у `plugins/<name>/` з `.claude-plugin/plugin.json`.
2. Додай запис у `.claude-plugin/marketplace.json`: `version` має збігатися з `plugin.json`, `source` відносний (`./plugins/<name>`).
3. Додай плагін у matrix у `.github/workflows/validate-plugins.yml`.
4. Відкрий PR. Мердж лише із зеленим CI.
5. Після мерджу в main: `claude plugin tag ./plugins/<name> --push`.

## Контакти
Питання і пропозиції — через GitHub Issues цього репозиторію. Вразливості — лише за процедурою з [SECURITY.md](SECURITY.md).
