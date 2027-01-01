# Заметки: product-manager

**Вид игры — только `specs/ui/` (утверждён 30.12.2026).** ART-3 отменён. Скиллы, роли, ТЗ и памятка обновлены; прежние копии в `.claude/backup-do-dizajna`. `setup.sh` из старого архива команды не запускать: вернёт старые скиллы.

## Важно для других

Одна строка на пункт: что изменилось и кого касается. Старше трёх дней — удалить.

- Ветка геймплея `gameplay-etap-1` уже целиком слита в `main` (3fb50bb, выпуск 2bc7a0a). `dev` и все `work/*` начаты с этого коммита: ждать слияния не нужно.
- Интерфейс уже разрезан на `src/ui.js` и `src/ui_*.js` (city, realm, army, court, diplo, tech, chron, menu). Для UI-1 проверить, что осталось.
- Репозиторий публичный: в файлах не писать домашние пути, почту и ключи.

## Папки

- Игра, ветка `dev`: `~/Desktop/Khanates_project/Khanates`
- `~/Desktop/Khanates_project/khanates-team`, ветка `team`
- `~/Desktop/Khanates_project/khanates-art`, ветка `work/art`
- `~/Desktop/Khanates_project/khanates-ui`, ветка `work/ui`
- `~/Desktop/Khanates_project/khanates-map`, ветка `work/map`
- `~/Desktop/Khanates_project/khanates-rules`, ветка `work/rules`
- Старая папка геймплея: `~/Desktop/Khanates_project/Khanates/.claude/worktrees/gameplay`, ветка `gameplay-etap-1`, изменений нет

## Сохранено

- `save/igra-2026-12-30`: `Khanates-new.html` (отдельная сборка игры, в истории её нет), два задания, архивы армии и портретов, `troyka-i-zum.jpg`. Сами файлы остались и в папке игры, git их не показывает (`.git/info/exclude`).
- Архив команды и папка `Agentic process` (его копия) не сохранены нарочно: внутри `.claude`.

## Делаю сейчас

Команда запущена 30.12 в 18:22 фоновыми агентами. PM-1 закончена, RUL-1 в `dev`. MAP-1 возвращена, жду новый коммит: тогда полный `check.sh` и парный замер `perf.js` с `ALONE=1`. Жду сдачу UI-1 и UI-4, лист ART-3.

## Сдано

## Дальше

## Чему научился

## Жду от других

## 01.01.2027, 02:30 — перезапуск по khanates-final.md

- Шаги 1 и 2 сделаны: `start` на GitHub, папки на месте, `start` влита в work/art, work/map, work/rules3, work/ui41 (все на 5fbe321), `obnovit.sh` — ГОТОВО, `WORK_UNTIL` = 202701011100.
- Удалённые md в игре возвращены, незакоммиченное в rules и art совпадало с `start` и убрано. Замков index.lock и старых процессов команды нет.
- Шаг 3 (чтение скиллов и ТЗ) не сделан: новая сессия начинает с него, потом шаг 4. Гагаши не запускались.
- 01.01: все папки команды и игра лежат в `~/Desktop/Khanates_project`. Папки `Working folders` больше нет: в шаге 5 Орхана про неё не спрашивать.

## 01.01.2027, 02:45 — смена до 11:00

- Шаг 3 прочитан. Доска переписана: починки START — RUL-48, UI-45, UI-46; марш MAP-46; окно войны UI-44; MAP-45 вошла в возврат MAP-42.
- Запускаю: merger (START), потом designer, designer-2, dev-ui, dev-ui-2, dev-map, dev-rules, tester, tester-2; досье Шеки ищет разовый помощник.
- Дальше: выпуск START, reviews/razbor-start.md, сверка курса, MAP-40/42/44.
- 02:45. Все восемь прочитали дизайн и работают. Загрузка: виноват buildHeights, файлы карты на время UI-46 у dev-ui-2; dev-map до его коммита не берёт MAP-40/42. Срок для merger: 04:30, потом решаем, вынимать ли мосты.
- 02:48. Замер merger: загрузка dev 4317 и 3714, start 5237 и 6330 мс, вся прибавка в buildHeights. Рывки карты есть и в dev: MAP-48, сначала замер в тишине. dev-ui-2 в ожидании Chrome делает UI-47, tester-2 разбирает картины и портреты по файлам. Длинные рендеры ждут сдачи UI-45 и UI-46.
