# Changelog — Anton Vampire

> Полная история развития проекта на основе 53 бэкапов репозитория + апдейты v1.3.0 и v1.3.1.
> Версии 4.0.0-beta — внутренняя нумерация периода миграции «Extreme Tweaker → Anton Vampire».
> Публичные релизы начинаются с **v1.0.1-beta** (бэкап №45).

Все даты приведены по состоянию на момент анализа бэкапов. Точные даты коммитов в
бэкапах не сохранялись — последовательность восстановлена по содержимому.

---

## Содержание

- [v1.3.1 (latest, CC BY-NC-SA 4.0 + любой системный шрифт + splash ×5 + фоны + чистка)](#v131--latest-cc-by-nc-sa-40--любой-системный-шрифт--splash-5--фоны--чистка)
- [v1.3.0 (GPL3 + security + переименование + перевод)](#v130--gpl3--security--переименование--перевод)
- [v1.2.2 (бэкап 59)](#v122--бэкап-59)
- [v1.2.1 (бэкап 58 — промежуточный, в репозиторий вошёл как 1.2.2)](#v121--бэкап-58)
- [v1.2.0-beta (бэкап 56)](#v120-beta--бэкап-56)
- [v1.0.9-beta (бэкап 54)](#v109-beta--бэкап-54)
- [v1.0.8-beta (бэкап 52)](#v108-beta--бэкап-52)
- [v1.0.7 (релиз, вошёл в 1.0.8-beta)](#v107--релиз-вошёл-в-108-beta)
- [v1.0.6-beta (бэкап 49)](#v106-beta--бэкап-49)
- [v1.0.5-beta (бэкап 47, URL загрузки v1.0.4-beta)](#v105-beta--бэкап-47-url-загрузки-v104-beta)
- [v1.0.1-beta (бэкап 45 — первый публичный релиз)](#v101-beta--бэкап-45--первый-публичный-релиз)
- [4.0.0-beta (бэкапы 1–44) — внутренний период разработки](#400-beta--бэкапы-144--внутренний-период-разработки)

---

## v1.3.1 · latest, CC BY-NC-SA 4.0 + любой системный шрифт + splash ×5 + фоны + чистка

**Версия в `package.json`:** `1.3.1`  ·  **Автор:** `ZikaSVG`  ·  **Лицензия:** `CC BY-NC-SA 4.0` (в v1.3.0 была GPL-3.0)

> Правки кода после релиза 1.3.0 + возврат лицензии CC BY-NC-SA 4.0,
> выбор места хранения данных Electron, встроенные фоны 1–4, в настройках
> шрифтов — абсолютно любой установленный в системе шрифт, логотип
> на splash-экране в 5 раз больше, +25 тем (итого 126), удаление мёртвых
> папок и вкладки GlazeWM + YASB.

### 📜 Лицензия — возврат к CC BY-NC-SA 4.0

- `LICENSE` — снова полный официальный текст CC BY-NC-SA 4.0 (20 850 байт,
  загружен с creativecommons.org) вместо GPL-3.0 из v1.3.0.
- `package.json`: `"license": "CC-BY-NC-SA-4.0"`, описание без упоминания GPL3.
- README.md и все страницы сайта (`web/`) — бейджи, разделы лицензии
  и футеры переведены на CC BY-NC-SA 4.0.
- Авторство All Tweaker не меняется: оригинал — scode18, лицензия MIT.

### 📦 Правки кода после релиза 1.3.0

- **`extreme_data/` → `user_data/`.** Папка данных переименована по всему коду:
  `main.js` (`PORTABLE_DATA_DIR`), renderer (`services.js` — `services_status.json`,
  `customization.js` — `cursors_cache/`), подписи кнопок (`📂 user_data`).
- **Удалён встроенный антивирусный модуль** (ClamAV + Loki): константы
  `AV_DIR` / `CLAM_DIR` / `LOKI_DIR` / `WATCH_CFG`, автосоздание
  `user_data/antivirus/`, чтение `watch.json`.
- **В настройках включён подраздел «🛠 Утилиты»** (раньше был закомментирован)
  и добавлен раздел «Сборка словарей» — документация build-системы
  (`tweaks/jsons/`, `npm run build:tabs`) прямо в приложении.
- **Сайт обновлён:** новые страницы `web/full-tweaks.html` (полный каталог твиков)
  и `web/tweaks.html`, обновлены `index.html` / `docs.html` / `changelog.html` /
  `transition.html` / `style.css`, добавлены `web/screenshot.jpg` и
  `web/old_background.png`. Папка `tools/` удалена из репозитория.

### 💾 Хранение данных Electron — выбор места

Новая настройка `General.electron_data_location`:

- `temp` (**по умолчанию**) — данные Chromium (кэш, сессия, GPU-шейдеры, дампы)
  пишутся в `%TEMP%\AntonVampire_userdata`; не засоряют папку программы и
  очищаются системной очисткой диска;
- `user_data` — в `user_data\electron_userdata` рядом с `.exe` (полная автономность).

Переключение — «Настройки → Интерфейс → 💾 Хранение данных Electron», применяется
после перезапуска. Значение читается **до** загрузки ConfigManager:
`readElectronDataLocation()` в `main.js` парсит `user_data/settings.json` напрямую.
Настройки приложения (`settings.json`, логи) всегда остаются в `user_data/`.

### 🗑 user_data\temp — удалена (не использовалась)

Папка `user_data\temp` создавалась при каждом запуске (`mkdirSync` +
`app.setPath('temp')`), но ни код приложения, ни Electron никогда не читали
`app.getPath('temp')` — мёртвая папка. Запись удалена из `sub` в
`setupPortableMode()`. Chromium по-прежнему использует системный `%TEMP%`
по умолчанию. Существующую пустую `user_data\temp` можно удалить вручную.

### 🩸 Встроенные фоны 1–4

Новая папка `assets/backgrounds/` с файлами `1.png` … `4.png` (1920×1080).
По умолчанию — фон `1` (настройка `General.background_id`). Выбор — «Настройки →
Обои → 🩸 Встроенные фоны». Кастомные обои добавляются и удаляются как раньше
и имеют приоритет над встроенными (кнопка «✕ Убрать фон» возвращает встроенный).
Новые IPC-каналы: `background:bundled`, `background:setBundled`.

### 🗳 Вкладка GlazeWM + YASB — удалена

Полностью: вкладка `glazewm-yasb.js`, 13 IPC-каналов `glazewm:*` / `yasb:*`,
API-объекты в preload, бэкап-папки `user_data/glazewm/` и `user_data/yasb/`
(создавались при старте), хелперы `backupCopy()` / `backupTimestamp()` /
`safeBackupName()`. Записи `'Yasb'` и `'GlazeWM'` удалены из `CONFIG_TARGETS`
в `src/main/customization.js`.

### 🔤 Шрифты — кастомные удалены, в настройках любой системный

Все кастомные шрифты удалены: `src/styles/fonts.css`, 13 пакетов `@fontsource/*`
из `dependencies` (и синхронизирован `package-lock.json`), записи в
`package.json.build.files`. Дефолты: `Segoe UI` / `Consolas`.

В настройках теперь можно выбрать **абсолютно любой шрифт, установленный
в системе** — не короткий фиксированный список. `main.js` собирает полный
список гарнитур через PowerShell + GDI+ (`InstalledFontCollection`, видит
и пользовательские шрифты HKCU; резерв — реестр Windows HKLM/HKCU),
новый IPC-канал `system:listFonts` (пустой результат не кэшируется —
повторная попытка при следующем открытии), в preload —
`api.system.listFonts()`.

Поле выбора — полноценный **выпадающий список**: клик по полю или кнопка
▾ открывают сразу **весь список шрифтов системы** (счётчик наверху —
«Всего шрифтов в системе: N»), каждый пункт отрисован **своим шрифтом**;
ввод — живой поиск по всем гарнитурам; стрелки ↑/↓ + Enter, выбор кликом,
Esc — закрыть; живое превью «Aa Аа 123» и мгновенное применение.
Встроенный короткий список остаётся только запасным вариантом на случай,
если системный перечислить не удалось. Первая версия поля на `datalist`
оказалась нерабочей — Chromium фильтровал подсказки по уже введённому
тексту и показывал единственный вариант, поэтому заменена на
собственный список.

### 🖼 Логотип splash-экрана — больше в 5 раз

Круг с логотипом: 116×116 → **580×580 px** (5× от исходного; на маленьких
окнах — `min(580px, 48vh)`), заглушка 🩸: 56 → 280 px, внутренний отступ
логотипа 8 → 18 px, усилено свечение рамки.

Размер переопределён **во всех 8 стилях оформления** (`default`,
`material3`, `materialmini`, `cyberpunk`, `minipunk`, `altpunk`, `kitty`,
`pixel`) — их правила `.splash-logo-wrap` загружаются после базовых стилей
из `index.html` и перекрывали размер кругами 80–100 px, из-за чего логотип
на практике становился меньше исходного. Теперь все стили дают один и тот
же круг ×5, сохраняя своё оформление (рамки, скругления, свечение).

### 🎨 +25 новых тем (итого 126)

Новая группа «🩸 Новые тёмные 2.0» в `assets/themes.json`: вампирская серия
(`vampire_blood`, `blood_moon_pro`, `royal_vampire`, `dark_crimson`, `wine_dark`),
нейтральные (`obsidian`, `carbon_fiber`, `slate_dark`, `steel_dark`, `matte_noir`),
цветные (`midnight_blue`, `forest_noir`, `dark_tea`, `coffee_dark`, `olive_dark`,
`amethyst`, `neon_orchid`, `electric_blue`, `tokyo_neon`, `sunset_dark`,
`arctic_dark`, `mint_dark`, `lavender_dark`, `peach_dark`, `sand_dark`).

### 📝 Авторство All Tweaker — исправлено

Создатель оригинала — **scode18** (Nikita Solomon), репозиторий
`github.com/scode18/All-Tweaker`, лицензия **MIT**. Исправлено
в README.md и web/transition.html. Anton Vampire — самостоятельный
проект ZikaSVG.

---

## v1.3.0  ·  GPL3 + security + переименование + перевод

**Версия в `package.json`:** `1.3.0`  ·  **Автор:** `ZikaSVG`  ·  **Лицензия:** `GPL-3.0` (раньше CC BY-NC-SA 4.0)

> Крупнейший апдейт после 1.0.7. Смена лицензии на GPL3, 10 закрытых security-дыр,
> переименование 293 «плохих» имён файлов на понятный русский с расшифровкой
> аббревиатур, новый Python-скрипт для перевода имён файлов на любой язык,
> переезд всех build-скриптов в `tweaks/jsons/`, новый `build_tabs.py` (раньше
> был весь закомментирован), 11 новых npm-скриптов.

### 📜 Лицензия GPL-3.0

- `LICENSE` — полный официальный текст GPL-3.0 (681 строка), загружен с gnu.org.
- В `package.json` добавлены поля `"license": "GPL-3.0"` и `"license": "LICENSE"` в `nsis`.
- Смена лицензии позволяет: коммерческое использование, обязательное
  предоставление исходников, обязательное сохранение авторства.
- Запрещено: закрытие кода, sublicense с дополнительными ограничениями.

### 🔒 Безопасность — закрыто 10 дыр

В `main.js` добавлены функции-валидаторы в `registerIpc()`:

```js
function safePath(relOrAbs, baseDir) {
  if (!relOrAbs || typeof relOrAbs !== 'string') return null;
  const abs = path.resolve(baseDir, relOrAbs);
  const rel = path.relative(baseDir, abs);
  if (rel.startsWith('..') || path.isAbsolute(rel)) return null;
  return abs;
}
function safeBasename(name) { /* no /, \\, .., control chars */ }
function safeHttpUrl(url) {
  // только http/https, запрет localhost, 127.0.0.1, 169.254.*, 10.*, 192.168.*, 172.16-31.*
}
function safeBackupName(name) { /* no path traversal, control chars */ }
function safeIpv4(ip) { /* проверка 4 октетов 0-255 */ }
function safeEnum(value, allowed) { /* whitelist enum */ }
```

| # | Дыра | Где | Фикс |
|---|---|---|---|
| 1 | Path traversal | `tabs:readJson`, `tabs:scanDir` | `safeTweakPath()` — путь должен быть внутри `tweaks/` |
| 2 | SSRF | `wallpapers:addFromUrl` | `safeHttpUrl()` — запрет private/link-local IP |
| 3 | Произвольное удаление файлов | `shell:deleteFile` | Только внутри `user_data/` |
| 4 | Произвольное открытие путей | `shell:openPath` | Только `tweaks/`, `user_data/`, user home, `~/.glzr/`, `~/.config/` |
| 5 | Command injection | `buildTabs:run` (`options.only`) | Только `[a-z0-9_-]+` |
| 6 | Command injection | `buildTools:run` (`scriptName`) | Только `[a-z0-9_-]+\.py` |
| 7 | Невалидированный IP | `netmon:resolveHost` | `safeIpv4()` — 4 октета 0-255 |
| 8 | Невалидированный enum | `security:audit` | `safeEnum()` — только `security/privacy/comfort` |
| 9 | Logger переполнение | `logger:info/warn/error` | Обрезка до 4000 символов |

### ✏️ Переименование файлов твиков (293 уникальных имени)

Все «плохие» имена файлов в `tweaks/` переименованы на понятный русский с
расшифровкой аббревиатур. Карта переименования в `python_utils/rename_map.py`
(340 записей, включая пути с подпапками).

#### Примеры до/после

| Было | Стало |
|---|---|
| `Disable Multi Plane Overlay.bat` | `Отключить Multi Plane Overlay (мультиплоскостной оверлей).bat` |
| `1.reg` | `Базовые твики реестра.reg` |
| `2.reg` | `Дополнительные твики реестра.reg` |
| `+fps.reg` | `Повышение FPS.reg` |
| `-inputlag tweak.reg` | `Снижение задержки ввода.reg` |
| `HPET _ boot tweaks (useplatformclock, disabledynamictick, legacy).bat` | `Твики HPET в загрузчике (useplatformclock, disabledynamictick, legacy).bat` |
| `Z1ppy 10 ms -INPUTLAG.bat` | `Снижение задержки ввода до 10 мс.bat` |
| `ИНТУРНУТ.bat` | `Внутренние твики.bat` |
| `KBDQS 10.reg` | `Размер очереди клавиатуры — 10.reg` |
| `MDQS 16.reg` | `Размер очереди мыши — 16.reg` |
| `BCD Tweaks.cmd` | `Твики BCD (конфигурация загрузки).cmd` |
| `Win32PrioritySeparation = 36.bat` | `Разделение приоритетов Win32 — 36.bat` |
| `SvcHostSplitThresholdInKB = 4294967295.bat` | `Порог разделения svchost — 4 ГБ (SvcHostSplitThresholdInKB=4294967295).bat` |
| `Crash Control (AutoReboot=0, CrashDump=0).bat` | `Управление аварийным завершением (без авторестарта и дампов).bat` |
| `NTFS tweaks (disablelastaccess, disable8dot3, TRIM, etc.).bat` | `Твики NTFS (отключение lastaccess, 8.3, TRIM и др.).bat` |

#### Что было переименовано

- **103 файла в QQNWR** — все с понятными именами и расшифровками
- **14 файлов в RapidOS** — Crash Control, NTFS, Power tweaks, и т.д.
- **56 файлов в ReviOS** — Win32PrioritySeparation, MMCSS, и т.д.
- **34 файла в XOS** — аналогично
- **30 файлов в RapidOS Power** — то же
- **И ещё 90+ в других сборках** — всего 293 уникальных имени, 382 вхождения

#### Инструменты

- `python_utils/rename_map.py` — карта переименования (340 записей)
- `python_utils/rename_tweak_files.py` — применяет переименование:
  1. Переименовывает файлы на диске
  2. Обновляет все 35 JSON-каталогов в `tweaks/jsons/`
  3. Обновляет `descriptions.txt` (87 ключей)
  4. Делает backup в `tweaks/_backups_rename_<timestamp>/`
  5. Идемпотентен
- Запуск: `python python_utils/rename_tweak_files.py` или `npm run rename:files`
- Dry-run: `npm run rename:dry`

### 🌐 Перевод имён файлов на другой язык (новое!)

`python_utils/translate_tweak_filenames.py` — рекурсивно переводит имена файлов
и папок в `tweaks/` на любой язык.

#### Возможности
- Два движка: `builtin` (встроенный словарь RU↔EN, офлайн) и `api` (внешний API).
- Переводит ТОЛЬКО имена файлов и папок (содержимое не трогает).
- В `descriptions.txt` переводит только ключи (имена файлов).
- Идемпотентен.
- Backup перед изменениями в `tweaks/_backups_translate_<lang>_<timestamp>/`.

#### Пример
```bash
# Русский → Английский
python python_utils/translate_tweak_filenames.py --to en

# Dry-run
python python_utils/translate_tweak_filenames.py --to en --dry

# Через API (нужен ключ)
python python_utils/translate_tweak_filenames.py --to es --engine api --api-key XXX
```

#### Пример перевода
```
Было: tweaks/Драйверы/Оптимизация Nvidia/Nvidia телеметрия отключение.bat
Стало: tweaks/Drivers/Nvidia Optimization/Nvidia telemetry disable.bat
```

Встроенный словарь содержит 200+ терминов: категории (Драйверы→Drivers),
глаголы (Отключить→Disable, Включить→Enable), существительные (телеметрия→telemetry,
службу→service), технические расшифровки (MMCSS→Multimedia Class Scheduler,
MPO→Multi-Plane Overlay, и т.д.).

### 🛠 Сборка словарей твиков — переезд в tweaks/jsons/

Все `build_*.py` скрипты теперь пишут JSON-каталоги в `tweaks/jsons/` (раньше
некоторые писали в корень `tweaks/`).

#### Что изменилось

| Скрипт | Было | Стало |
|---|---|---|
| `build_tabs.py` | **полностью закомментирован** (689 строк `# `) | **полностью переписан** (310 рабочих строк), пишет в `tweaks/jsons/` |
| `build_removal_json.py` | `tweaks/removal_tabs.json` (корень) | `tweaks/jsons/removal_tabs.json` |
| `build_hardening_json.py` | `tweaks/*.json` (корень) | `tweaks/jsons/*.json` |
| `build_full_tabs.py` | `tweaks/*.json` (корень) | `tweaks/jsons/*.json` |
| `build_apps_json.py` | `tweaks/jsons/apps_optimization_tabs.json` | без изменений |
| `build_drivers_json.py` | `tweaks/jsons/drivers_tabs.json` | без изменений |
| `generate_vivetool_tweaks.py` | `tweaks/jsons/vivetool_*.json` | без изменений |

Все скрипты теперь используют единый паттерн:
```python
ROOT = Path(__file__).resolve().parent.parent
TWEAKS_DIR = ROOT / "tweaks"
JSONS_DIR = ROOT / "tweaks" / "jsons"
JSONS_DIR.mkdir(parents=True, exist_ok=True)
```

### 📦 Новые npm-скрипты

В `package.json` добавлены 7 новых скриптов:

```json
"build:tabs": "python python_utils/build_all_tabs.py",
"rename:files": "python python_utils/rename_tweak_files.py",
"rename:dry": "python python_utils/rename_tweak_files.py --dry",
"translate:en": "python python_utils/translate_tweak_filenames.py --to en",
"translate:ru": "python python_utils/translate_tweak_filenames.py --to ru",
"translate:dry": "python python_utils/translate_tweak_filenames.py --to en --dry",
"audit": "python python_utils/audit_tweaks.py"
```

### 🐍 Python-утилиты (11 скриптов)

| Скрипт | Назначение | Новое? |
|---|---|---|
| `audit_tweaks.py` | Проверка целостности метаданных | нет |
| `build_all_tabs.py` | Оркестратор всех генераторов | нет |
| `build_apps_json.py` | `apps_optimization_tabs.json` | нет |
| `build_drivers_json.py` | `drivers_tabs.json` | нет |
| `build_full_tabs.py` | Расширенный `tabs.json` | обновлён |
| `build_hardening_json.py` | HardeningKitty JSONs | обновлён |
| `build_removal_json.py` | `removal_tabs.json` | обновлён |
| `build_tabs.py` | Главный генератор OS-сборок | **переписан** |
| `generate_powerkiller_scripts.py` | Генератор PowerKiller .bat | нет |
| `generate_vivetool_tweaks.py` | Генератор ViVeTool .bat + JSONs | нет |
| `rename_map.py` | Карта переименования (340 записей) | **НОВОЕ** |
| `rename_tweak_files.py` | Переименование + обновление JSONs | **НОВОЕ** |
| `translate_tweak_filenames.py` | Перевод имён RU↔EN↔любой | **НОВОЕ** |

### 🛠 Код

#### main.js
- Добавлены security-хелперы (см. выше).
- Обновлены 8 IPC-обработчиков с валидацией.
- Поиск `build_tabs.py` теперь проверяет `python_utils/` (основной путь) и корень (fallback).
- Размер: 84 959 → ~85 500 байт (+540).

#### preload.js
- Без изменений (10 173 байта).

#### package.json
- Версия: `1.2.2` → `1.3.0`.
- Имя пакета: `extreme-tweaker` → `anton-vampire`.
- `appId`: `com.extreme.tweaker` → `com.anton.vampire`.
- Добавлены поля: `license`, `repository`, `bugs`.
- Добавлены 7 новых npm-скриптов.
- В `nsis` добавлен `"license": "LICENSE"` — теперь установщик показывает GPL3.
- В `extraResources` добавлен `python_utils/` — теперь утилиты доступны в portable-режиме.
- В `files` добавлены исключения для `_backups_*` — backup-папки не попадают в сборку.

### 🌐 Сайт

Полный редизайн всех 5 страниц сайта в `web/`:

| Файл | Линий | Описание |
|---|---:|---|
| `index.html` | 700 | Hero, terminal demo, 8 stat-карточек, 4 карточки «Что нового в 1.3.0», сетка 13 вкладок, 14 chips, 4 highlight-блока, download |
| `docs.html` | 1250 | Sticky TOC, 25 разделов, 13 вкладок подробно, VampireOS, ViVeTool, GlazeWM+YASB, Python-утилиты, переименование, перевод |
| `transition.html` | 678 | VS-сравнение All Tweaker → Anton Vampire v1.3.0, changelog-таблица, стек, архитектура |
| `changelog.html` | 1447 | Sticky TOC, 11 версий, v1.3.0 — самый большой раздел |
| `style.css` | 1934 | Material You (Gothic Vampire Edition), 30 секций, кровавая луна, gradient text, mobile responsive |

Все 5 страниц используют одинаковую навигацию: Главная / Переход / Документация / Changelog / GitHub.
Badge: `v1.3.0`. Footer: `© 2026 ZikaSVG · v1.3.0 · GPL-3.0`.

### 📚 README

Полностью переписан — 903 строки (раньше 694). Структура:
- Шапка с лого + бейджи + ссылки на v1.3.0
- 🩸 Что это · ✨ Что нового в 1.3.0 · ⚡ GPL-3.0 · 🔒 Безопасность v1.3.0
- 🚀 Установка одной командой
- 🧛 13 вкладок · 📦 Твики · 🐍 11 Python-утилит
- 🛠 Сборка словарей · ✏️ Переименование · 🌐 Перевод файлов
- 🧛 VampireOS · ⚡ ViVeTool · 🎨 GlazeWM+YASB
- ⚙️ Механики · 📁 Структура · ⚙️ Конфиг · 💼 Portable · 🎨 Свои твики
- 🩺 Troubleshooting · ⌨️ Горячие клавиши · 🔒 Безопасность · 📜 Лицензия
- ❤️ Благодарности · ⚠️ Отказ · 🔗 Ссылки

### 📦 Структура tweaks/jsons/ (51 JSON-каталог)

```
tweaks/jsons/
├── apps_optimization_tabs.json
├── apps_tabs.json
├── atlas_os_customization_tabs.json
├── atlas_os_privacy_tabs.json
├── atlas_os_tabs.json
├── drivers_tabs.json              ← обновлён (103 QQNWR + 14 RapidOS переименованы)
├── drugoe_power_tabs.json
├── extreme_os_privacy_tabs.json
├── hardening_kitty_comfort_tabs.json
├── hardening_kitty_security_tabs.json
├── igromanoff_power_tabs.json
├── immortal_os_comfort_tabs.json
├── immortal_os_power_tabs.json
├── immortal_os_privacy_tabs.json
├── immortal_os_tabs.json
├── immortalos_tweaks_comfort_tabs.json
├── immortalos_tweaks_privacy_tabs.json
├── marty_files_customization_tabs.json
├── marty_files_tabs.json
├── rapid_os_customization_tabs.json
├── rapid_os_tabs.json             ← обновлён (14 плохих имён переименованы)
├── removal_tabs.json
├── revi_os_customization_tabs.json
├── revi_os_tabs.json              ← обновлён (56 плохих имён переименованы)
├── skhemy_gde_zagruzhennost_protsessora_100_power_tabs.json
├── synergy_os_comfort_tabs.json
├── synergy_os_customization_tabs.json
├── synergy_os_power_tabs.json
├── synergy_os_privacy_tabs.json
├── synergy_os_tabs.json
├── synergyos_tweaks_comfort_tabs.json
├── synergyos_tweaks_privacy_tabs.json
├── system_x_power_tabs.json
├── system_x_tabs.json
├── vain_os_comfort_tabs.json
├── vain_os_customization_tabs.json
├── vain_os_power_tabs.json
├── vain_os_privacy_tabs.json
├── vain_os_tabs.json
├── vivetool_25h2_tabs.json
├── vivetool_26h2_tabs.json
├── vivetool_customization_tabs.json
├── x_os_comfort_tabs.json
├── x_os_customization_tabs.json
├── x_os_legacy_power_tabs.json
├── x_os_power_tabs.json
├── x_os_privacy_tabs.json
├── x_os_tabs.json
├── xos_customization_tabs.json
├── xos_privacy_tabs.json
└── xos_tabs.json
```

### 🩹 Bugfixes

Все bugfixes из v1.2.0-beta, v1.2.1, v1.2.2 сохранены. Дополнительно:
- **#005 (v1.3.0):** `build_tabs.py` был полностью закомментирован (689 строк `# `)
  — переписан с нуля как рабочий скрипт.
- **#006 (v1.3.0):** `build_removal_json.py`, `build_hardening_json.py`,
  `build_full_tabs.py` писали JSON в корень `tweaks/` — переведены в `tweaks/jsons/`.

### 📐 Размер файлов

| Файл | v1.2.2 | v1.3.0 | Δ |
|---|---:|---:|---:|
| `main.js` | 84 959 | ~85 500 | +540 (security) |
| `preload.js` | 10 173 | 10 173 | 0 |
| `package.json` | 2 006 | 2 350 | +344 (license, scripts, repository) |
| `LICENSE` | 18 802 (CC) | 34 838 (GPL3) | +16 036 |
| `README.md` | 33 722 | ~45 000 | +11 278 (полный редизайн) |
| `web/index.html` | 28 159 | ~32 000 | +3 841 |
| `web/docs.html` | 62 007 | ~76 000 | +14 000 |
| `web/transition.html` | 21 505 | ~30 500 | +9 000 |
| `web/changelog.html` | 92 678 | ~94 000 | +1 322 |
| `web/style.css` | 35 833 | ~55 000 | +19 000 |
| `python_utils/build_tabs.py` | 18 644 (закомм.) | 12 500 (рабочий) | -6 144 |
| `python_utils/rename_map.py` | — | 18 000 | +18 000 (NEW) |
| `python_utils/rename_tweak_files.py` | — | 9 500 | +9 500 (NEW) |
| `python_utils/translate_tweak_filenames.py` | — | 22 000 | +22 000 (NEW) |

---

## v1.2.2  ·  бэкап 59

**Версия в `package.json`:** `1.2.2`  ·  **Автор:** `ZikaSVG`  ·  **Описание:** `Anton Vampire — Windows optimizer`

> Релиз на GitHub: [v1.2.2](https://github.com/ZikaSVG/Anton-Vampire/releases/tag/v1.2.2)
> Setup: `Anton.Vampire.Setup.1.2.2.exe` · Portable: `Anton.Vampire.Portable.rar`

### 🎨 Визуальные изменения

#### Обои
- **Главный экран:** Обновлён на высококонтрастный арт в стиле **«Winter Gothic»** —
  аниме-вампирша с чёрными крыльями и цепями на фоне багровой луны и готического замка.
  Палитра смещена в холодные серебристо-стальные тона с акцентами глубокого синего
  и ледяного голубого (в духе темы `winter_sorceress`).
- **Раздел VampireOS:** Динамичный арт с летучими мышами и крупной надписью
  «VAMPIRE OS», выполненный в той же холодной монохромной гамме.

#### Тема по умолчанию
- **Возвращена классическая `catppuccin_mocha`** (мягкий пастельный фиолетовый на
  тёмном фоне). В 1.2.0-beta её временно заменяла `vampire_the_masquerade`.
- Тема `vampire_os` осталась в списке доступных.

#### Новые темы (6 шт.)
В `assets/themes.json` добавлена категория зимних/северных тем в стиле Nord и
Catppuccin. Общее количество тем увеличилось с **94 → 101**.

| Тема | Палитра |
|---|---|
| `winter_sorceress` | ледяной голубой + стальной серый + глубокий синий |
| `ice_witch` | морозный белый + индиго + серебро |
| `neon_dreams` | холодный неон + чёрный + бирюза |
| `gothic_castle` | графитовый + кроваво-красный + золото |
| `astral_moon` | тёмно-фиолетовый + серебро + астра |
| `silent_hollow` | приглушённый серо-зелёный + чёрный |

Также ранее в 1.2.1 добавлена тема `vampire_os` (чистый чёрный + ярко-красный акцент).

### 🚀 Новые твики и функции

#### Твики QQNWR (97 файлов)
Добавлена огромная база твиков для тонкой настройки системы от сообщества QQNWR.
Расположение: `tweaks/Драйверы/QQNWR/`. Состав:

- **Реестровые оптимизации** (`+fps.reg`, `-inputlag tweak.reg`, `CPU Optimization.reg`,
  `Boost FPS 1.reg`, `Mouse Fix.reg`, `Network Boost.reg`, `System Boost.reg`,
  `1. Registry Tweaks.reg`, `2. Extra Registry Tweaks.reg`).
- **Memory Management Optimizations** (Credit: EverythingTech) — отключение
  `LargeSystemCache`, `DisablePagingExecutive`, настройка `SystemPages`,
  `NonPagedPoolQuota`, `PagedPoolQuota`.
- **Энергопотребление CPU** — `DisableEnergyEstimation.reg`,
  `DisableEnergyLogging.reg`, `DisableCpuPwrThrottling.reg`,
  `3 Disable Power Throttling.reg`, `4. FixCpuStockSpeed.bat`.
- **Spectre / Meltdown** — `3 Disable Spectre _ Meltdown Windows Patches.reg`
  (отключение защитных патчей, повышающее производительность ценой безопасности).
- **BCD-твики** — `BCD Tweaks.cmd`, `BCDEdit Tweaks.cmd` (tsc, x2apic, debug,
  bootux, hypervisorlaunchtype).
- **Сеть и TCP/IP** — `AutotuningLevel Disabled` (без bufferbloat, ниже скорость),
  `AutotuningLevel Normal` (нормальная скорость, есть bufferbloat),
  `Network Throttling Disable`, `Network TCP Tweaks`, `Disable Nagle Algorithm`.
- **USB / PCI** — `3. Remove Power Saving Features On USB Devices.bat`,
  `Disable USB Power Saving`, `PCI Express ASPM Disable`.
- **Службы** — `8. Disable File History Service.reg`,
  `9. Large system cache.reg`, `Disable Anti Malware Service Executable.reg`,
  `6 Turn Off Auto Windows Updates.cmd`.
- **UAC** — `5 Disable UAC.reg`.
- **Приоритеты процессов** — `Default CSRSS Priority.reg`,
  `Default lsass Priority.reg`, `Default winlogon Priority.reg`,
  `Decrease Delay.reg`, `Win32PrioritySeparation.reg`.
- **GPU-твики** — `GPU Priority.reg`, `Gpupriority.reg`, `Hardware Accelerated GPU Scheduling.reg`.
- **GameDVR / FSO** — `Disable Game DVR.reg`, `Disable Fullscreen Optimizations.reg`,
  `Disable Game Bar.reg`.
- **Телеметрия** — `Disable Telemetry.reg`, `Disable Cortana.reg`,
  `Disable Web Search.reg`, `Disable Activity Feed.reg`.

#### Твики для мыши (9 скриптов)
Новая категория «Мышка» (`tweaks/Драйверы/Мышка/`):

- `8000 Гц.cmd` — повышение частоты опроса USB-мыши до 8000 Гц.
- `Mouse Optimizations.bat` — общий твик отклика мыши.
- `MouseFix.bat` / `MouseFix - Default.bat` — исправление ускорения мыши
  (MouseSpeed=0, MouseThreshold1=0, MouseThreshold2=0) + отмена.
- `макс отклик.bat` — максимальный отклик.
- `хз.cmd` — экспериментальный твик.
- `Гц.cmd` — управление частотой опроса.

#### Вкладка «Кастомизация» — ViVeTool
Добавлена поддержка управления скрытыми функциями Windows 11 (25H2 и 26H2) через
утилиту **ViVeTool** прямо из интерфейса. См. отдельный раздел ниже.

#### Вкладка GlazeWM + YASB (новая)
Добавлен полноценный редактор конфигураций для тайлового оконного менеджера
**GlazeWM** и статус-бара **YASB**:

- **GlazeWM** — редактирование `~/.glzr/glazewm/config.yaml`,
  резервное копирование в `<user_data>/glazewm/`, восстановление из бэкапа,
  перезагрузка GlazeWM через IPC.
- **YASB** — редактирование `~/.config/yasb/config.yaml` и `styles.css`,
  отдельные бэкапы в `<user_data>/yasb/`, восстановление.
- Визуальный редактор виджетов YASB (left/center/right зоны), парсер YAML-массивов,
  добавление/удаление виджетов из списка `ADDABLE`.

### ⚡ ViVeTool (25H2 / 26H2)

В разделе **Кастомизация** появилась новая вкладка **«🚀 ViVeTool»**. Она позволяет
включать скрытые функции Windows, которые ещё не активированы Microsoft.

#### Структура твиков
- **Windows 11 25H2** — 42 BAT-твика в `tweaks/Кастомизация/Windows 25H2/`
  (сборка 26200.9278+).
- **Windows 11 26H2** — 47 BAT-твиков в `tweaks/Кастомизация/Windows 26H2/`
  (сборка 26300.8493+).
- Для каждого твика есть парный «отмена» в поддиректории `отмена/` (42+47 файлов).
- Сгенерированные JSON-каталоги в `tweaks/jsons/`:
  `vivetool_25h2_tabs.json`, `vivetool_26h2_tabs.json`, `vivetool_customization_tabs.json`.

#### Примеры включаемых функций 25H2
- Protected Print Mode · Новое поведение автоскрытия панели задач · Пакет функций
  мая/июня/июля/августа/сентября 2026 · Режим Xbox ·
  Кнопка принудительного завершения работы на панели задач ·
  Вспомогательные компоненты · Новый диалог автозапуска ·
  Индикатор указателя · Новая анимация загрузки ·
  Страница Feature Flags в Windows Update.

#### Примеры включаемых функций 26H2
- Feature Flags page (в т.ч. через Windows Update) · Protected Print Mode ·
  Быстрые действия в поиске · Восстановление до точки во времени ·
  Вспомогательные компоненты · Индикатор указателя ·
  Новая анимация загрузки · Новый диалог автозапуска (AutoPlay).

#### Управление
- Кнопки **«Включить» (enable)** и **«Отменить» (disable)** генерируют и
  запускают BAT-файлы с командами `/id:<featureID>`.
- BAT автоматически ищет `ViVeTool.exe` вверх по дереву каталогов
  (1..5 уровней) — больше не зависит от глубины вложенности папки.
- **Встроенная справка** в интерфейсе: что такое Controlled Feature Rollout и
  как работают команды `enable`, `disable`, `query`, `reset`, `fullreset`.

### 🛠 Код

#### Новые IPC-каналы (main.js, всего +14)

| Канал | Назначение |
|---|---|
| `glazewm:read-config` | Чтение `~/.glzr/glazewm/config.yaml` |
| `glazewm:write-config` | Запись конфига GlazeWM |
| `glazewm:reload` | Перезапуск GlazeWM (через `taskkill` + `start`) |
| `glazewm:backup` | Резервное копирование конфига с таймстампом |
| `glazewm:list-backups` | Список бэкапов в `<user_data>/glazewm/` |
| `glazewm:restore` | Восстановление из бэкапа по имени |
| `yasb:read-config` | Чтение `~/.config/yasb/config.yaml` |
| `yasb:read-styles` | Чтение `~/.config/yasb/styles.css` |
| `yasb:write-config` | Запись конфига YASB |
| `yasb:write-styles` | Запись стилей YASB |
| `yasb:backup` | Бэкап обоих файлов (config.yaml + styles.css) |
| `yasb:list-backups` | Список бэкапов |
| `yasb:restore` | Восстановление (принимает объект payload) |
| `extreme-data:open` | Открытие папки `user_data/` в проводнике |

В preload.js добавлены объекты `glazewm`, `yasb`, `extremeData` (всего +21 строка).

#### Изменения в существующем коде

- **Bugfix `7z.exe` → `7za.exe`:** В `extractCursorArchive()` исправлен путь к
  архиватору 7-Zip — теперь используется `Utils/7za.exe` вместо `Utils/7z.exe`,
  сообщение об ошибке приведено в соответствие.
- **Bugfix `Pretty-Cursors` repo:** В `GITHUB_REPO` для курсоров изменён владелец
  с `anton18-png/Pretty-Cursors` на `ZikaSVG/Pretty-Cursors` (репозиторий переехал
  вместе со сменой автора в v1.0.5-beta).

#### Размер файлов

| Файл | v1.0.1-beta (45) | v1.2.2 (59) | Δ |
|---|---:|---:|---:|
| `main.js` | 76 712 | 84 959 | +8 247 |
| `preload.js` | 9 143 | 10 173 | +1 030 |
| `package.json` | 2 006 | 2 006 | 0 |
| `README.md` | — | 33 722 | +33 722 |
| `LICENSE` | — | 18 802 | +18 802 |

Всего IPC-каналов: 103 в preload (+14), 97 в main (+14).

### 📦 Структура tweaks/

В v1.2.2 структура `tweaks/` претерпела рефакторинг: большинство категорий теперь
содержат только «активные» твики + JSON-каталоги, а bulky-репозиторий из 2500+
файлов остался в build-артефактах.

| Категория | Файлов | Назначение |
|---|---:|---|
| `Драйверы/` | 149 | Драйвера + реестр + **QQNWR (97)** + Мышка (7) + Твики (9) |
| `Кастомизация/` | 129 | AtlasOS, MartyFiles, RapidOS, ReviOS, SynergyOS, VainOS, XOS + **Windows 25H2 (42+42)** + **Windows 26H2 (47+47)** |
| `Электропитание/` | 56 | Igromanoff, ImmortalOS, SynergyOS, SystemX, VainOS, XOS, xOS, AMD&INTEL, Адские/Популярные/Все режимы |
| `GameMode/` | 1 | `VampireOS.bat` (главный BAT-файл VampireOS) |
| `jsons/` | 4 | `drivers_tabs.json`, `vivetool_25h2_tabs.json`, `vivetool_26h2_tabs.json`, `vivetool_customization_tabs.json` |
| `Оптимизация/` | 1 | Apps (каталог-заглушка, дополняется из JSON) |
| **Итого файлов** | **340** | (включая `.bat`, `.ps1`, `.reg`, `.cmd`, `.pow`, `.json`) |

### 🐍 Python-утилиты

В проекте появилась директория `python_utils/` со скриптами-генераторами:

| Скрипт | Назначение |
|---|---|
| `audit_tweaks.py` | Проверка целостности метаданных твиков: поиск «сирот» (файлов, не упомянутых в JSON) и битых ссылок (JSON ссылается на несуществующие файлы). Формат вывода: `ITEM\|MISSING\|<path>\|<source_json>`, `ITEM\|ORPHAN\|<path>\|-`, `END\|checked=N\|missing=N\|orphans=N`. |
| `build_apps_json.py` | Генератор `apps_optimization_tabs.json` для вкладки «Приложения». |
| `build_drivers_json.py` | Генератор `drivers_tabs.json` для вкладки «Драйверы». |
| `build_full_tabs.py` | Расширенный оркестратор сборки всех JSON-каталогов. |
| `generate_vivetool_tweaks.py` | Генератор BAT-файлов и JSON-каталогов для вкладки ViVeTool (25H2/26H2). Создаёт `tweaks/Кастомизация/Windows 25H2/*.bat` + `отмена/*.bat` и `tweaks/jsons/vivetool_*_tabs.json`. BAT сам ищет ViVeTool.exe вверх по дереву (1..5 уровней). |

### 🩸 VampireOS (обновлённый)

Изменения в `tweaks/GameMode/VampireOS.bat` и связанных BAT-файлах:

- **Категория «Мышь» обновлена** — `MouseSpeed=0`, `MouseThreshold1/2=0`,
  автозамена отключена. Соответствует новым твитам «Мышка» в `tweaks/Драйверы/Мышка/`.
- **11 новых твиков VampireOS** добавлены в версии 1.2.1 и наследованы в 1.2.2:
  отключение `WpnService` (push-уведомления), `Smart App Control`,
  `Search Indexing`, `Xbox Game Bar`, `Store AutoUpdate`, `Auto-Reboot`,
  `DevHome`/`Outlook` (блокировка), `Kernel Paging` (DisablePagingExecutive),
  `MSRT Telemetry`, фоновых UWP-приложений.
- **Скрипт идемпотентен** — повторный запуск VampireOS.bat корректно удаляет
  старые копии планов электропитания и создаёт заново.

### 🧛 Планы электропитания VampireOS

Создаются 8 схем (`Add_Blood_Energy.bat` в `tweaks/Электропитание/PowerKiller/`):

| План | База | GUID | Назначение |
|---|---|---|---|
| Balanced Performance | Сбалансированная | `90a358c8-3bbc-4fb3-8b4e-d7ab065d2614` | Повседневная работа |
| Maximum Performance | Высокая производительность | `a1b2c3d4-e5f6-4789-a0ab-cdef12345678` | Игры, тяжёлое ПО |
| Power Saving | Экономия энергии | `d8e76bb7-6943-4b7c-ab30-441296b72264` | Максимум автономности |
| NFS Racing | Высокая производительность | `b2c3d4e5-f6a7-4890-b1c2-def345678901` | Гонки, стабильный фреймтайм |
| Shooter Low-Latency | Высокая производительность | `c3d4e5f6-a7b8-4901-c2d3-ef456789012` | Шутеры |
| Minimal Input Lag | Высокая производительность | `d4e5f6a7-b8c9-4012-d3e4-f56789012345` | Киберспорт |
| Energetic Death | Высокая производительность | `7f8e9d0c-1b2a-4c3d-9e8f-a0b1c2d3e4f5` | Экстрим / бенчмарки |
| Power Killer | Высокая производительность | `8f0a1b2c-3d4e-5f60-a1b2-c3d4e5f60718` | Абсолютный максимум |

### 🩹 Исправления (bugfixes)

- **#001** — В `PK_Activate_InputLag.bat` исправлена опечатка: параметр `bc5038f7`
  (PROCTHROTTLEMAX) теперь соответствует таблице плана (исправлено в 1.2.0-beta,
  сохранено в 1.2.2).
- **#002** — Архиватор 7-Zip: путь изменён с `Utils/7z.exe` на `Utils/7za.exe`
  (исправляет «7z.exe не найден» при установке курсоров).
- **#003** — `GITHUB_REPO` для курсоров `Pretty-Cursors` обновлён с
  `anton18-png/Pretty-Cursors` на `ZikaSVG/Pretty-Cursors` (репозиторий переехал).
- **#004** — BAT-твики ViVeTool теперь самостоятельно ищут `ViVeTool.exe` вверх
  по дереву (1..5 уровней), что убирает зависимость от глубины вложенности.

### 📚 Документация

- `README.md` полностью переписан — 694 строки. Добавлены:
  - раздел **«✨ Новое в 1.2.2»**;
  - раздел **«⚡ ViVeTool (25H2 / 26H2)»** с описанием концепции Controlled Feature Rollout;
  - расширенный раздел **«🧛 Планы электропитания VampireOS»** с таблицей 8 схем;
  - раздел **«⚡ Техническая документация powercfg»** — разбор архитектуры скрипта,
    таблицы GUID'ов (subgroup + setting), детальный разбор каждого из 8 планов,
    риски и рекомендации;
  - обновлённая таблица **«13 вкладок»** с пометкой новых категорий VampireOS;
  - обновлён раздел **«🛠 Утилиты сборки»** (добавлен `generate_vivetool_tweaks.py`).
- Добавлен файл `LICENSE` (CC BY-NC-SA 4.0, 18 802 байта).

### 🌐 Веб-сайт

`web/` в v1.2.2 содержит те же 4 файла, что и v1.2.0-beta, но в `index.html`,
`docs.html`, `transition.html` упоминаются изменения 1.2.1 (новые обои, 11 твиков
VampireOS, тема `vampire_os`). Сайт под версию 1.2.2 на момент релиза не обновлён.

---

## v1.2.1  ·  бэкап 58

> В архиве этот бэкап — частичный (только `python_utils/`, `src/`, `tweaks/`).
> Финальный сайт v1.2.1 вошёл в бэкап 59 как устоявшийся вариант до 1.2.2.

### 🎨 Визуальные изменения

#### Новые обои
- **Главный экран:** `main_bg_v2.png` — обновлённый арт для Anton Vampire.
- **Раздел VampireOS:** `vampire_os_bg_v2.png` — обновлённый арт с вампирской
  эстетикой (чёрный + ярко-красный).

#### Тема `vampire_os`
- Добавлена новая тема: чёрный фон + ярко-красный акцент. Общее число тем
  увеличилось до 95 (включая `cyberpunk_pink` и `cyberpunk_purple`, добавленные в 1.0.8-beta).

### 🚀 Новые твики и функции

#### 11 новых BAT-твиков VampireOS
В категорию «🔔 Уведомления и фон» добавлены:

1. **Отключение WpnService** — push-уведомления Windows.
2. **Скрытие Windows Update** из интерфейса.
3. **Smart App Control off** — отключение SAC.
4. **Search Indexing off** — отключение индексирования поиска.
5. **Xbox Game Bar off** — отключение Game Bar.
6. **Store AutoUpdate off** — отключение автообновления Microsoft Store.
7. **Auto-Reboot off** — отключение автоматической перезагрузки после обновлений.
8. **DevHome / Outlook block** — блокировка установки DevHome и Outlook (новое UWP).
9. **Kernel Paging off** — `DisablePagingExecutive=1`.
10. **MSRT Telemetry off** — отключение телеметрии Malicious Software Removal Tool.
11. **Background UWP off** — отключение фоновых UWP-приложений.

### 🛠 Код

- `tweaks/GameMode/VampireOS.bat` расширен 11 новыми блоками.
- `assets/themes.json` пополнен темой `vampire_os`.
- В `web/index.html` и `web/transition.html` добавлены блоки про 1.2.1 (новые обои,
  11 твиков, новая тема).
- В `web/docs.html` расширено описание вкладки «Вампир (VampireOS)» с указанием
  новой категории «🔔 Уведомления и фон».

### 🐍 Python-утилиты (бэкап 58)

В `python_utils/` присутствуют:
- `build_apps_json.py` (4 949 байт)
- `build_drivers_json.py` (8 463 байт)
- `build_hardening_json.py` (11 719 байт)
- `build_removal_json.py` (4 614 байт)
- `build_tabs.py` (24 659 байт)
- `generate_powerkiller_scripts.py` (36 804 байт) — генератор BAT-файлов PowerKiller
  и планов VampireOS (`PK_*.bat`, `Add_Blood_Energy.bat`, `Remove_Blood_Energy.bat`).

### 📦 Структура tweaks/ (бэкап 58)

| Категория | Содержимое |
|---|---|
| `GameMode/` | `VampireOS.bat` |
| `Электропитание/PowerKiller/` | `Add_Blood_Energy.bat`, `Old_Blood_Energy.bat`, `PK_Activate_*.bat` (7 шт.), `PK_Create_All_Plans.bat`, `PK_CPU_Throttle.bat`, `PK_Disable_Logs.bat`, `PK_PCI_D3Cold.bat`, `PK_Power_Throttling_DynamicTick.bat`, `PK_Revert_All.bat`, `PK_Timeouts.bat`, `PK_USB_Power.bat`, `Remove_Blood_Energy.bat` |
| `Драйверы/` | DirectX, Звук, Клавиатура, Оптимизация Amd/Intel/Nvidia, Память, Сеть и интернет, Твики |
| `Кастомизация/` | AtlasOS-Tweaks, MartyFiles, RapidOS-Tweaks, ReviOS-Tweaks, SynergyOS-Tweaks, VainOS-Tweaks, XOS-Tweaks |
| `Электропитание/` | Igromanoff, ImmortalOS-Tweaks, SynergyOS-Tweaks, SystemX, VainOS-Tweaks, XOS-Tweaks, xOS, Адские режимы, Все планы, Другое, Популярные, Схемы AMD&INTEL, Схемы 100% CPU |

---

## v1.2.0-beta  ·  бэкап 56

**Версия:** `1.2.0-beta`  ·  **Автор:** `ZikaSVG`

### 🎨 Визуальные изменения

#### Новый логотип
- Обновлён `assets/icon.png` (логотип программы).
- Размер иконки в README увеличен с 96px до 130px.

#### Смена дефолтов
- **CSS-стиль по умолчанию:** `materialmini` (был `default`/`material3`).
- **Тема по умолчанию:** `vampire_the_masquerade` (заменила `catppuccin_mocha`).

#### 8 CSS-стилей в `src/styles/`

| Стиль | Файл | Размер, байт |
|---|---|---:|
| Material 3 | `default.css` | 117 413 |
| Pixel | `pixel.css` | 125 733 |
| Material You | `material3.css` | 136 448 |
| Pretty Kitty | `kitty.css` | 135 671 |
| Cyberpunk 2077 | `cyberpunk.css` | 126 949 |
| Mini Punk | `minipunk.css` | 126 535 |
| Alt Punk | `altpunk.css` | 107 070 |
| **Material Mini** ← default | `materialmini.css` | 136 993 |

### 📖 Техническая документация по планам VampireOS

В `README.md` добавлен большой раздел **«⚡ Техническая документация `powercfg`»**
(200+ строк). Разобрано:

- **Архитектура скрипта** — шаблон `powercfg /list | findstr` →
  `/duplicatescheme` → `/changename` → `/setacvalueindex` + `/setdcvalueindex`,
  подавление `>nul` и `2>&1`.
- **Ключевые GUID'ы**:
  - Subgroup: `SUB_PROCESSOR` `54533251-82be-4824-96c1-47b60b740d00`,
    `SUB_VIDEO` `7516b95f-f776-4464-8c53-06167f40cc99`,
    `SUB_DISK` `0012ee47-9041-4b5d-9b77-535fba8b1442`,
    `SUB_USB` `2a737441-1930-4402-8d77-b2bebba308a3`.
  - Setting: `PROCTHROTTLEMIN`, `PROCTHROTTLEMAX`, `VIDEOIDLE`, `IDLEDISABLE`,
    `PERFBOOSTMODE`, `PERFBOOSTPOL`, `PERFEPP`, `PERFDISTRIBUTETYPE`,
    `SYSCOOLPOL`, `CPMINCORES`, `CPMAXCORES`, `DISKIDLE`, `USBSUSPEND`.
- **AC/DC-логика** — явное пояснение, что `/setacvalueindex` применяется от сети,
  `/setdcvalueindex` — от батареи.
- **Детальный разбор каждого из 8 планов** с таблицами AC/DC значений и эффектов.
- **Безопасные vs агрессивные** — Balanced/Maximum/Power Saving помечены как
  безопасные, Energetic Death / Power Killer — как экстремальные.
- **Blood Energy разделители** — пояснение, что `CommandFlags = 32` создаёт
  разделитель в контекстном меню, а не отдельный пункт.

### 🧩 Кнопка «📖 Как это работает»

В master-detail планов VampireOS (вкладка `power.js`) появилась кнопка,
открывающая модальное окно с пошаговым разбором выбранной схемы:
- разбор каждого параметра плана;
- таблица GUID'ов подсистем и настроек;
- пояснение AC/DC-логики;
- пометки «безопасно» / «агрессивно».

### 🛠 Код

- `src/renderer/tabs/power.js` (44 688 байт) — добавлена логика модального окна
  с разбором `powercfg`.
- `src/renderer/tabs/hard-optimization.js` (36 354 байт) — обновлены категории
  VampireOS, добавлена категория «🔔 Уведомления и фон» (позже в 1.2.1 наполнена
  11 твитами).
- `src/renderer/tabs/game-mode.js` (29 160 байт) — обновлён список 14 планов
  электропитания и Power Killer.
- `src/renderer/tabs/home.js` (11 067 байт) — обновлён polling CPU/GPU/RAM/диск.
- `src/renderer/tabs/settings.js` (49 234 байта) — обновлены настройки дефолтов.

### 🐛 Bugfixes

- **#001 (1.2.0-beta):** В `PK_Activate_InputLag.bat` исправлена опечатка —
  параметр `bc5038f7` (PROCTHROTTLEMAX) теперь соответствует таблице плана.
  Ранее использовался неверный GUID, что приводило к тихому сбою `powercfg`.

### 🧪 Статус бета

Версия помечена как **beta**: документация дополняется для редких параметров
(`HETEROCLASS`, `LATENCYHINTPOLICY`), часть формулировок UI может меняться.
Функционально все BAT-файлы и планы стабильны.

### 📦 Структура tweaks/ (бэкап 56)

| Категория | Файлов |
|---|---:|
| `Электропитание/` | 56 (вкл. PowerKiller с `Add_Blood_Energy.bat`, `Old_Blood_Energy.bat`, `Remove_Blood_Energy.bat`, `PK_Activate_*.bat` × 7, `PK_Create_All_Plans.bat`, `PK_Revert_All.bat`, `PK_Timeouts.bat`, `PK_CPU_Throttle.bat`, `PK_Disable_Logs.bat`, `PK_PCI_D3Cold.bat`, `PK_Power_Throttling_DynamicTick.bat`, `PK_USB_Power.bat`) |
| `Драйверы/` | 56 |
| `GameMode/` | 9 (VampireOS.bat + 8 PK_*.bat) |
| `Кастомизация/` | — |
| `Оптимизация/` | — |

### 🌐 Веб-сайт (бэкап 56)

- `web/index.html` (472 строки) — добавлены блоки про 1.2.0-beta (новый логотип,
  смена дефолтов, `vampire_the_masquerade`).
- `web/docs.html` (990 строк) — добавлен раздел про 1.2.0-beta.
- `web/transition.html` — обновлён заголовок до «v1.2.0-beta».
- `web/style.css` (1 121 строка) — материалистичная готическая палитра.

---

## v1.0.9-beta  ·  бэкап 54

**Версия:** `1.0.9-beta`  ·  **Автор:** `ZikaSVG`

### 🛠 Код

- Бэкап частичный (`README.md`, `assets/`, `index.html`, `package.json`, `src/`, `tweaks/`, `web/`).
- `src/main/tweak-runner.js` (26 043 байта) — выделен в отдельный модуль,
  ранее был инлайнен в `main.js`.
- `src/renderer/sections.js` (1 033 байта) — мини-модуль со списком секций.
- `src/renderer/tabs/`:
  - `home.js` (11 128 байт) — обновлён polling.
  - `optimization.js` (41 571 байт) — добавлены категории Apps.
  - `services-table.json` (63 044 байта) — расширена таблица служб
    (с 59 045 байт в 1.0.8-beta до 63 044).
  - `settings.js` (49 299 байт) — обновлены настройки.

### 📦 Структура tweaks/ (бэкап 54)

- Большая чистка: убраны категории GameMode, Optimization, Customization,
  Power, Services, Settings, HardOptimization.
- Оставлены только: `Безопасность`, `Драйверы`, `Кастомизация`, `Оптимизация`,
  `Приватность`, `Удаление`, `Удобство`, `Электропитание`, `Главная`.
- Всего 1 файл (твики вынесены в build-артефакты).

### 🌐 Веб-сайт

- `web/index.html` (556 строк) — обновлён badge до `v1.0.9-beta`.

---

## v1.0.8-beta  ·  бэкап 52

**Версия:** `1.0.8-beta`  ·  **Автор:** `ZikaSVG`

> В `README.md` этой версии впервые появляется раздел **«✨ Новое в 1.0.7»**
> (релиз v1.0.7 фактически опубликован как v1.0.8-beta из-за ошибки нумерации).

### ✨ Новое в 1.0.7

#### 💀 Смертельная оптимизация (hard-optimization.js)
Отдельная вкладка с необратимым BAT-твиком. 9 категорий, ~100 групп изменений
в реестре и службах:
- Службы → `Start=4` (отключено) для 200+ служб.
- Реестр → `Win32PrioritySeparation=38`, `DisablePagingExecutive=1`,
  `Memory Compression=off`, `MSI Mode=on`, BCD-твики.
- Сеть → `DefaultTTL=65`, `TCP No Delay=1`, `Wi-Fi Sense=off`.
- Проводник → классическое контекстное меню, `MenuShowDelay=0`.
- Мышь → `MouseSpeed=0`, автозамена off.
- Принтеры → Spooler, Fax, DPS, WerSvc off.
- Журналы → `AutoBackupLogFiles=off`, очистка через `wevtutil`.
- Прочее → `ReserveManager`, `Storage Sense`, `GameDVR`, `FSO` off.
- Меню «Создать» → `.bat`, `.reg`, `.ps1`, `.vbs`, подменю питания.

> ⚠️ Только для стационарных ПК, только с резервной копией.

#### 🎮 Игровой режим 2.0

14 готовых планов электропитания:

| План | Описание |
|---|---|
| `Amit_v1_lowlatency` | Низкая задержка ввода |
| `Amit_v2_extreme performance` | Максимум |
| `Amit_v3_low latency` | Минимальная задержка |
| `Atlas Power Plan` | От AtlasOS |
| `Bitsum Highest Performance` | Максимальная частота |
| `Calypto` | Баланс |
| `GGOSv0_8_5_Idle_Enabled` | GGOS с idle |
| `Light pow v` | Лёгкий |
| `Muren_Idle_Enabled` | Muren с idle |
| `Quaked Ultimate Performance Idle Off` | Максимум, idle off |
| `Quaked Ultimate Performance` | Абсолютный максимум |
| `Unixcorn_Idle_Enabled` | Unixcorn с idle |
| `XOS imribiy` | От XOS |
| `Zoyata_Low Latency` | Для шутеров |

- **Power Killer** — 6 функций: таймауты AC/DC, CPU Throttle off,
  Power Throttling & Dynamic Tick, USB Power (LPM/D3Cold), PCI D3Cold,
  диагностические журналы.
- **Оптимизация служб** — 200+ служб в `SAFE_SERVICES`, автобэкап `.reg`,
  fallback `Start=3`, защищённые категории (питание, ввод, сеть, темы, ядра).
- **Защита от дубликатов** при импорте планов.

#### 🔋 Электропитание
- Power Killer (6 функций).
- Таблица результатов тестирования планов.
- ~80 источников питания (XOS, ImmortalOS, SystemX, Igromanoff, VainOS, SynergyOS, Другое).

#### ⚙️ Службы (полноценный менеджер)
- Таблица: имя, описание, статус, действия, теги сборок.
- Поиск по имени и описанию.
- Массовое управление (включение/отключение).
- Статусы через `Get_Services_Status.bat`.
- Кнопки ▶ Вкл / ⏹ Выкл в каждой строке.
- Бэкап `Services_Backup.reg` + восстановление.
- Теги сборок (ReviOS, AtlasOS, XOS, VainOS).
- `services-table.json` (59 045 байт) — каталог 200+ служб.

#### 🎨 8 CSS-стилей
- Добавлены **Cyberpunk 2077** (`cyberpunk.css`), **Mini Punk** (`minipunk.css`),
  **Alt Punk** (`altpunk.css`), **Material Mini** (`materialmini.css`).
- Раньше было 4 стиля (Material 3, Pixel, Material You, Pretty Kitty), стало 8.

#### 🌈 ~100+ тем в 12 группах
- Material 3, светлые, тёмные ttkbootstrap, тёмные от разработчика, от Антона,
  от Русланчика, игровые (Vampire: The Masquerade, CS 1.6, CS 2, Diablo,
  Cyberpunk 2077 ×5), Catppuccin ×4, Dark Reader ×22, Curated 2.0 ×17.
- В `assets/themes.json` стало 94 темы (+2 к 1.0.5: `cyberpunk_pink`, `cyberpunk_purple`).

#### 🕹 Cyberpunk 2077 UI
- Неоновый интерфейс, жёлто-голубые акценты, глитч-эффекты.
- Реализован через `cyberpunk.css` (126 949 байт).

### 🛠 Код

- `src/renderer/app.js` (29 371 байт) — добавлена логика Cyberpunk UI,
  state layers, tonal-контейнеры.
- `src/renderer/tabs/hard-optimization.js` (21 171 байт) — новая вкладка
  «Смертельная оптимизация».
- `src/renderer/tabs/home.js` (11 120 байт) — обновлён.
- `src/renderer/tabs/optimization.js` (41 539 байт) — расширены категории.
- `src/renderer/tabs/services.js` (28 144 байта) — новая вкладка «Службы».
- `src/renderer/tabs/services-table.json` (59 045 байт) — каталог 200+ служб.
- `src/renderer/tabs/settings.js` (49 226 байт) — обновлены настройки.
- В `tweaks/` появились поддиректории: `cleaner/`, `fixes/`, `remove_apps/`,
  `remove_components/`, `security/`.

### 📦 Структура tweaks/ (бэкап 52)

| Категория | Файлов |
|---|---:|
| `Драйверы/` | 49 |
| `GameMode/` | 1 (`Hard_Optimization.bat`) |
| `Исправления/` | 3 |
| **Итого** | **53** |

### 🌐 Веб-сайт

- `web/index.html` (556 строк) — badge `v1.0.8-beta`, добавлен раздел про
  8 CSS-стилей и Cyberpunk UI.
- `web/docs.html` (933 строки) — расширена документация.
- `web/transition.html` — обновлён.
- `web/style.css` (1 208 строк) — финальный вариант стилей.

---

## v1.0.7  ·  релиз (вошёл в 1.0.8-beta)

См. выше — все изменения v1.0.7 фактически вошли в релиз v1.0.8-beta.

---

## v1.0.6-beta  ·  бэкап 49

**Версия:** `1.0.6-beta`  ·  **Автор:** `ZikaSVG`

### 🛠 Код

- Бэкап частичный (`README.md`, `assets/`, `build_drivers_json.py`, `package.json`, `web/`).
- `build_drivers_json.py` — впервые появился генератор `drivers_tabs.json`
  для вкладки «Драйверы».
- `web/` остался без изменений (стиль v1.0.5-beta).

### 📦 Структура

- `assets/themes.json` — 92 темы (без изменений относительно v1.0.5-beta).

---

## v1.0.5-beta  ·  бэкап 47 (URL загрузки v1.0.4-beta)

**Версия в `package.json`:** `1.0.5-beta`
**URL загрузки в README:** `v1.0.4-beta` (расхождение сохранено как есть)

### 🚀 Главное изменение — смена автора

- **Автор в `package.json`:** `Anton18-PNG` → `ZikaSVG`.
- **Homepage:** `https://anton18-png.github.io/Anton-Vampire/...` →
  `https://ZikaSVG.github.io/Anton-Vampire/...`.
- **Ссылки на скачивание в README:** `github.com/anton18-png/Anton-Vampire/...` →
  `github.com/ZikaSVG/Anton-Vampire/...`.
- **GITHUB_REPO для курсоров** (в main.js): `anton18-png/Pretty-Cursors` →
  `ZikaSVG/Pretty-Cursors` (полностью исправлено в v1.2.2).

### 🛠 Код

- Бэкап частичный (`LICENSE`, `README.md`, `assets/`, `index.html`, `package.json`,
  `src/`, `tweaks/`, `web/`).
- В `src/renderer/tabs/` появились `customization.js` (26 044 байта),
  `game-mode.js` (20 391 байт), `optimization.js` (35 001 байт).
- В `src/renderer/themes.js` — комментарий «Все темы проекта — вынесены в
  `assets/themes.json`» (темы экспортированы во внешний JSON).
- В `tweaks/` добавлена директория `_backups/` с 7 BAT-файлами.

### 📦 Структура tweaks/ (бэкап 47)

| Категория | Файлов |
|---|---:|
| `_backups/` | 7 |
| **Итого** | **7** |

### 🌐 Веб-сайт

- `web/index.html` (352 строки) — впервые вынесен в отдельный `style.css` (494 строки).
- Заголовок: «Anton Vampire — Cyberpunk Optimizer · v1.0.5-beta».

---

## v1.0.1-beta  ·  бэкап 45  ·  первый публичный релиз

**Версия:** `1.0.1-beta`  ·  **Автор:** `Anton18-PNG`
**URL загрузки в README:** `v1.0.0-beta`

> Несмотря на версию в `package.json` `1.0.1-beta`, в README указан
> URL `v1.0.0-beta`. Это первый публичный релиз после 44 бэкапов
> внутренней разработки.

### 📦 Что в релизе

| Файл | Размер, байт |
|---|---:|
| `main.js` | 76 712 |
| `preload.js` | 9 143 |
| `package.json` | 2 006 |
| `README.md` | 14 868 (489 строк) |
| `index.html` | 5 046 |
| `audit_tweaks.py` | (присутствует в бэкапе) |
| `build_all_tabs.py` | (присутствует) |

### ✨ Возможности

#### 🎨 Интерфейс
- **Material You (Material 3 Expressiv)** — скругления 16–32px, tonal-контейнеры,
  state layers.
- **Vapor-тема по умолчанию** — `vampire_the_masquerade`.
- **~80 тем** в 10 группах с превью.
- **4 CSS-стиля**: Material 3 · Pixel · Material You · Pretty Kitty.
- **6 шрифтовых слотов** (heading / body / mono × latin / cyr) + веса 100–900.
- **Splash-screen** с прогрессом.
- **Панель лога** с автопрокруткой и стримом.
- **Toast-уведомления**.
- **Звуки** на Web Audio API (клик, hover, успех, ошибка).
- **Эффект стекла**: `none` / `glass` / `aero` (Mica/Acrylic).

#### 🛡️ 11 вкладок

| # | Вкладка | Что делает |
|---|---|---|
| 1 | 🏠 Главная | Приветствие, живой polling CPU/GPU/RAM/диск |
| 2 | 🛡️ Безопасность | 3 аудита (21+14+13), Firewall, NetMon, HTML-отчёты |
| 3 | 🚀 Автозагрузка | Папки, реестр, задачи, службы + категоризация |
| 4 | ⚡ Оптимизация | 7 источников + вендор-панель (NVIDIA/AMD/Intel/DX/OpenGL) |
| 5 | 🧹 Очистка | 12 секций: шейдеры, логи, кэши, Windows Update, Temp, диск |
| 6 | ⚜️ Исправления | DISM, SFC, CHKDSK, сеть, устройства, игры, hero-блок отката |
| 7 | 🎮 Игровой режим | Применить/откатить, 200+ служб в `Start=4` |
| 8 | 🔋 Электропитание | Таблица тестов планов + 8 источников схем + `.pow` |
| 9 | 🎨 Кастомизация | Курсоры с превью + 4 источника твиков |
| 10 | 📦 Приложения | Appx, Defender/Edge/OneDrive/WebView2 в 4 режимах |
| 11 | ⚙️ Настройки | 6 под-вкладок, ~80 тем, шрифты, утилиты, обои |

#### ⚙️ Механики
- **6 режимов запуска твиков**: `default` · `no_launcher` · `launcher` · `powerrun` · `nsudolg` (TrustedInstaller) · `cmd`.
- **Патчинг `.bat`**: вырезает `pause`/`timeout`/`choice`, превращает `start` → `start /b ""`.
- **Стрим вывода** с авто-декодингом UTF-8 → cp866 fallback.
- **Пары «твик ↔ отмена»** с кнопкой ↩.
- **Preload** тяжёлых данных (startup, apps, audits) + lazy-вкладки.
- **Portable mode**: всё в `user_data/` рядом с `.exe`.

### 🛠 Код

#### Структура src/
```
src/
├── main/
│   ├── config.js
├── renderer/
│   ├── app.js
│   ├── sections.js
│   ├── sidebar.js
│   ├── themes.js
│   ├── logger.js
│   ├── components/  (checkbox.js, dropdown.js)
│   ├── styles/      (style-loader.js)
│   ├── tabs/        (12 файлов вкладок)
│   └── utils/       (icons.js)
└── styles/          (4 CSS-стиля)
```

#### IPC-каналы (83 в main.js, 89 в preload.js)

Полный список сгруппирован по модулям:

- **app:** `version`, `userDataPath`, `rootDir`, `portableDir`, `isAdmin`, `username`, `icon`.
- **config:** `get`, `set`, `getAll`, `reset`.
- **logger:** `info`, `warn`, `error`, `setEnabled`.
- **tabs:** `data`, `readJson`, `scanDir`.
- **apps:** `list`, `detect`, `remove`.
- **tweaks:** `run`, `runCommand`, `runMany`, `probe`, `runStream`, `runCommandStream`,
  `listDir`, `listDirs`, `listDirRecursive`, `describe`, `describeMany`.
- **cursors:** `list`, `download`, `install`, `activate`, `uninstall`, `uninstallAll`, `openFolder`.
- **security:** `audit`, `firewallStatus`, `setFirewallStatus`.
- **firewall:** `pickExe`, `list`, `add`, `set`, `remove`.
- **comfort:** `getState`, `setItem`.
- **netmon:** `snapshot`, `ports`, `resolveHost`.
- **startup:** `list`, `describe`, `enable`, `disable`, `delete`.
- **shell:** `openExternal`, `openPath`, `deleteFile`, `saveHtmlReport`.
- **dialog:** `pickFile`, `pickFiles`, `pickFolder`.
- **window:** `minimize`, `maximize`, `isMaximized`, `toggleFullscreen`, `close`,
  `setBackgroundMaterial`.
- **hardware:** `stats`.
- **background:** `save`, `clear`, `get`, `default`.
- **wallpapers:** `list`, `addFromFile`, `addFromUrl`, `remove`, `openFolder`.
- **buildTabs:** `run`, `pickPython`.
- **buildTools:** `list`, `run`.

### 📦 Структура tweaks/

В релизе `tweaks/` практически пуст — каталоги в build-артефактах:
- `GameMode/` (пусто на момент релиза)
- Категории формируются динамически из JSON-каталогов.

### 🌐 Веб-сайт

- `web/index.html` (1 417 строк) — единственная страница с inline-CSS.
- `web/docs.html` (1 717 строк) — расширенная документация.
- `web/transition.html` — страница перехода All Tweaker → Anton Vampire.

---

## 4.0.0-beta  ·  бэкапы 1–44  ·  внутренний период разработки

> Внутренняя нумерация периода миграции «Extreme Tweaker → Anton Vampire».
> Ни один бэкап этого периода не публиковался.

### Хронология по ключевым бэкапам

#### Бэкап 1 — старт Electron-миграции

- **Имя проекта:** `extreme-tweaker` (сохранено из Python-проекта).
- **Описание:** `Extreme Tweaker — Windows optimizer (Electron edition)`.
- **Автор:** `Anton18-PNG`.
- **`productName`:** `Extreme Tweaker`.
- **Заголовок окна:** `Extreme Tweaker v4 Beta`.
- **main.js:** 6 957 байт, 21 IPC в preload, 20 в main.
- **preload.js:** 1 529 байт.
- **Твики:** 2 BAT-файла в `GameMode/`.

##### Структура src/
```
src/
├── main/
│   ├── config.js
│   ├── tweak-runner.js
├── renderer/
│   ├── app.js
│   ├── sections.js
│   ├── sidebar.js
│   ├── components/  (checkbox.js)
│   ├── tabs/        (app-uninstaller, cleaner, fixes, game-mode, optimization, settings)
│   └── utils/
└── styles/          (main.css)
```

##### IPC-каналы (20 в main)
- **config:** `get`, `set`, `getAll`, `reset`.
- **logger:** `info`, `warn`, `error`.
- **tabs:** `data`.
- **tweaks:** `run`, `runCommand`, `runMany`, `probe`.
- **shell:** `openExternal`, `openPath`.
- **dialog:** `pickFile`.
- **window:** `toggleFullscreen`, `minimize`, `close`.
- **app:** `version`, `userDataPath`.
- **background:** `clear`, `get`, `save` (только в preload).

#### Бэкапы 2–9 — ранняя реструктуризация

- **Бэкап 2:** +2 321 байт в main.js. Удалены `background:*`, `window:isMaximized`,
  `window:maximize`. Tab `home.js` заменён на набор `app-uninstaller`, `cleaner`,
  `fixes`, `game-mode`, `optimization`.
- **Бэкап 3:** **Проект переименован в Anton Vampire.** `description` →
  `Anton Vampire — Windows optimizer`. `productName` → `Anton Vampire`.
  `homepage` → `https://anton18-png.github.io/Extreme/`.
  +7 601 байт в main.js. Добавлены wallpapers IPC + `tweaks:describe/describeMany/listDir/listDirRecursive/listDirs`.
- **Бэкап 4:** +6 010 байт в main.js. Добавлены `app:icon`, `app:username`, `hardware:stats`.
- **Бэкап 5:** Удалены `tweaks:describe*` и `tweaks:listDir*`. Tab `home.js` возвращён.
- **Бэкапы 6–9:** Стабилизация. В 6 добавлены 41 preload-канал и 39 main-каналов
  (фактически первый «полный» API). В 7 добавлен `optimization.js` и `main.css`.
  В 8 добавлены `tweaks:runCommandStream`, `tweaks:runStream`, `tweaks:stream-data`,
  `tweaks:stream-end` (стриминг вывода). В 9 восстановлены все каналы из 8.

#### Бэкап 10 — крупное расширение

- **main.js:** 29 726 байт (+5 683 от 9).
- **preload.js:** 6 478 байт (+1 735).
- **IPC:** 62 в preload, 59 в main.
- **Новое:**
  - `app:isAdmin`, `app:icon`, `app:username`, `hardware:stats`.
  - Полный модуль **customization** (16 каналов): `activateCursor`, `backupConfig`,
    `checkUXTP`, `deleteBackup`, `deployConfig`, `installCursor`, `installTheme`,
    `installTool`, `listBackups`, `listConfigs`, `listCursors`, `listThemes`,
    `openInExplorer`, `restoreBackup`, `uninstallCursor`, `uninstallTheme`,
    `uninstallUXTP`.
  - `tweaks:runCommandStream`, `tweaks:runStream`.
- **Структура src/main/:** `config.js`, `customization.js`, `logger.js`,
  `tabs-data.js`, `tweak-runner.js`.
- **Структура src/renderer/tabs/:** `app-uninstaller.js`, `appx-actions.ps1`,
  `appx-detect.ps1`, `appx-list.ps1`, `appx-remove.ps1`, `cleaner.js`,
  `customization-data.js`, `customization.js`, `fixes.js`, `game-mode.js`,
  `home.js`, `optimization.js`, `power.js`, `settings.js`, `tabs.rar`.
- **Components:** `checkbox.js`, `dropdown.js`.
- **Utils:** `icons.js`.

#### Бэкапы 12–14 — стабилизация

- **Бэкап 12:** +962 байт в main.js. Добавлены `dialog:pickFiles`, `dialog:pickFolder`,
  `window:setBackgroundMaterial` (Mica/Acrylic).
- **Бэкап 13:** +1 241 байт. Восстановлены все IPC каналы. Tab `customization.js`
  и `settings.js` вернулись. Убран `cleaner.js`.
- **Бэкап 14:** +0 байт в main.js. Tab `cleaner.js` вернулся.

#### Бэкап 16 — автозагрузка

- **Новое:** `startup:list`, `startup:describe`, `startup:enable`,
  `startup:disable`, `startup:delete`.
- Tab `startup.js` (отдельный модуль).
- Удалены tabs `app-uninstaller`, `fixes`, `optimization`, `settings`.

#### Бэкап 19 — security audit

- **Новое:** `security:audit`, `security:audit-chunk`.
- В tabs/ появились `comfort-check.bat`, `comfort-report.ps1`,
  `privacy-check.bat`, `privacy-report.ps1`, `security-check.bat`,
  `security-report.ps1`, `security.js`.

#### Бэкап 20 — Firewall + NetMon

- **main.js:** +15 813 байт (самый большой прирост за один шаг).
- **Новое:** `comfort:getState`, `comfort:setItem`, `firewall:add`, `firewall:list`,
  `firewall:pickExe`, `firewall:remove`, `firewall:set`, `netmon:snapshot`.
- Три аудита: Защита (21), Приватность (14), Удобство (13). Парсинг
  `ITEM|severity|id|name|result|expected`. HTML-отчёты через Save Dialog.

#### Бэкап 21 — стабилизация

- Восстановлены все каналы из 20. Tab `security.js` вернулся.

#### Бэкапы 24–29 — portable mode

- **Бэкап 24:** +83 IPC канала в preload. Tab `cleaner.js`, `customization-data.js`,
  `customization.js` вернулись. `fixes.js` убран.
- **Бэкап 26:** Новое: `app:portableDir` (отдельная папка `user_data/`),
  `logger:setEnabled`. Удалены tabs `home.js`, `security.js`, `settings.js`,
  `startup.js`, `tabs.rar`. Добавлены `cleaner.js`, `fixes.js`.
- **Бэкап 27:** Восстановлены tabs `security.js`, `settings.js`, `startup.js`, `tabs.rar`.
- **Бэкап 28:** Убраны tabs `optimization.js`, `settings.js`.
- **Бэкап 29:** Tab `home.js` вернулся. Добавлены `optimization.js`, `settings.js`.
  Убраны `power.js`, `security.js`, `sources.js`.

#### Бэкап 30 — JSON-каталоги

- В корне появились `_power_tabs.json`, `_privacy_tabs.json`,
  `_security_tabs.json`, `_tabs.json`.
- Tab `sources.js` заменил `optimization.js`.

#### Бэкап 31 — первый build_tabs.py

- **main.js:** 59 421 байт (+5 575 от 30).
- **Новое:** `apps:detect`, `apps:list`, `tabs:readJson`, `tabs:scanDir`.
- В корне появился `build_tabs.py` — первый Python-генератор каталогов.
- В `tweaks/` — 16 JSON-каталогов: `_power_tabs`, `apps_tabs`, `atlas_os_privacy_tabs`,
  `extreme_os_privacy_tabs`, `hardening_kitty_comfort_tabs`,
  `hardening_kitty_security_tabs`, `igromanoff_power_tabs`, `immortal_os_tabs`,
  `marty_files_tabs`, `synergy_os_tabs`, `system_x_power_tabs`, `system_x_tabs`,
  `vain_os_tabs`, `x_os_power_tabs`, `xos_privacy_tabs`, `xos_tabs`.
- Добавлены шрифты `@fontsource/`: ibm-plex-mono, inter, jersey-10,
  jetbrains-mono, pixelify-sans, press-start-2p, silkscreen, ubuntu, vt323.

#### Бэкап 32 — buildTabs IPC

- **main.js:** 62 096 байт (+2 675).
- **Новое:** `buildTabs:pickPython`, `buildTabs:run` (запуск Python-генераторов
  из интерфейса).
- Tab `power-table.json` (структура планов электропитания).

#### Бэкап 33 — refactor customization → cursors

- **main.js:** 77 009 байт (+14 913).
- **Новое:** `cursors:activate`, `cursors:download`, `cursors:install`,
  `cursors:list`, `cursors:openFolder`, `cursors:uninstall`, `cursors:uninstallAll`.
- **Удалено (refactor):** все 18 `customization:*` каналов.
- Tab `customization.js` убран, добавлены `power-table.json`, `power.js`, `settings.js`.

#### Бэкап 34 — стабилизация

- Восстановлены все IPC каналы из 33. Tabs `app-uninstaller.js`, `security.js`,
  `startup.js` вернулись.

#### Бэкап 35 — refactor

- Tabs `app-uninstaller.js`, `customization.js`, `security.js`, `startup.js`
  вернулись. `home.js` убран. В src/main появился `startup.js`.

#### Бэкап 36 — security audit refactor

- **main.js:** 75 455 байт.
- Tab `home.js` вернулся. Tab `security/` (директория с подмодулями):
  `audit-shared.js`, `comfort-panel.js`, `comfort-toggles.js`, `firewall.js`, `index.js`.

#### Бэкапы 37–39 — стабилизация

- **Бэкап 37:** Убраны `settings.js` и `config.js`. -8 864 байт в main.js.
- **Бэкап 38:** Убраны `netmon:ports`, `shell:deleteFile`, `shell:saveHtmlReport`.
- **Бэкап 39:** Убраны `security:firewallStatus`, `security:setFirewallStatus`.
  Tabs `settings.js` вернулся. В src/main — `merged_project.txt` (временный файл).

#### Бэкап 40 — полный IPC набор

- Восстановлены все 87 preload каналов.

#### Бэкап 41 — CSS-стили в src/styles

- В src/renderer появилась директория `styles/` с `default.css`, `kitty.css`,
  `material3.css`. Убраны `settings.js` и `main.css`.

#### Бэкап 42 — стабилизация

- Tabs `settings.js` вернулся. Появилась директория `security/` в tabs.
- Все директории renderer (`__main__`, `components`, `styles`, `tabs`, `utils`)
  временно убраны.
- В `src/styles` добавлены `default.css`, `kitty.css`, `main.css`, `material3.css`.

#### Бэкап 43 — build_hardening_json.py

- В корне появился `build_hardening_json.py` — генератор JSON для HardeningKitty.
- Восстановлены директории renderer. Убраны `settings.js`, `sources.js`,
  `default.css`, `kitty.css`, `material3.css`, `pixel.css`.

#### Бэкап 44 — оркестратор build_all_tabs

- В корне появились `build_all_tabs.py`, `build_apps_json.py`,
  `build_drivers_json.py`, `build_removal_json.py`.
- Tab `settings.js` и `sources.js` вернулись.
- В `src/renderer/styles/` добавлен `style-loader.js` (динамическая загрузка стилей).
- Tab `app-uninstaller.js`, `customization.js`, `optimization.js`, `power.js` убраны.

---

## 📊 Сводная таблица эволюции

### Размер main.js и preload.js

| Бэкап | Версия | main.js | preload.js | IPC (main) | IPC (preload) |
|---:|---|---:|---:|---:|---:|
| 1 | 4.0.0-beta | 6 957 | 1 529 | 20 | 21 |
| 3 | 4.0.0-beta | 16 879 | 2 596 | 25 | 24 |
| 10 | 4.0.0-beta | 29 726 | 6 478 | 59 | 62 |
| 14 | 4.0.0-beta | 31 887 | 7 360 | 64 | 68 |
| 20 | 4.0.0-beta | 52 871 | 8 642 | 78 | 83 |
| 31 | 4.0.0-beta | 59 421 | 9 180 | 84 | 90 |
| 36 | 4.0.0-beta | 75 455 | 8 364 | 76 | 82 |
| 45 | **1.0.1-beta** | 76 712 | 9 143 | 83 | 89 |
| 59 | **1.2.2** | **84 959** | **10 173** | **97** | **103** |

### Эволюция числа тем

| Версия | Тем | Δ |
|---|---:|---|
| 1.0.1-beta (бэкап 45) | ~80 | — |
| 1.0.5-beta (бэкап 47) | 92 | +12 |
| 1.0.8-beta (бэкап 52) | 94 | +2 (`cyberpunk_pink`, `cyberpunk_purple`) |
| 1.2.0-beta (бэкап 56) | 94 | 0 |
| 1.2.1 (бэкап 58) | 95 | +1 (`vampire_os`) |
| **1.2.2 (бэкап 59)** | **101** | **+6** (`winter_sorceress`, `ice_witch`, `neon_dreams`, `gothic_castle`, `astral_moon`, `silent_hollow`) |

### Эволюция CSS-стилей

| Версия | Стили |
|---|---|
| 1.0.1-beta | 4: Material 3, Pixel, Material You, Pretty Kitty |
| 1.0.5-beta | 4 (без изменений) |
| **1.0.7 / 1.0.8-beta** | **8**: + Cyberpunk 2077, Mini Punk, Alt Punk, Material Mini |
| 1.2.0-beta | 8 (без изменений, `materialmini` стал дефолтом) |
| 1.2.2 | 8 (без изменений, дефолт вернулся на `catppuccin_mocha`-стиль) |

### Эволюция числа вкладок

| Версия | Вкладок | Список |
|---|---:|---|
| 4.0.0-beta (бэкап 1) | 6 | app-uninstaller, cleaner, fixes, game-mode, optimization, settings |
| 4.0.0-beta (бэкап 14) | 7 | + home, power |
| 4.0.0-beta (бэкап 19) | 8 | + security |
| 4.0.0-beta (бэкап 31) | 9 | + startup |
| **1.0.1-beta** | **11** | Главная, Безопасность, Автозагрузка, Оптимизация, Очистка, Исправления, Игровой режим, Электропитание, Кастомизация, Приложения, Настройки |
| **1.0.7 / 1.0.8-beta** | **12** | + Смертельная оптимизация (hard-optimization), + Службы |
| **1.2.0-beta** | **13** | + Вампир (VampireOS), Электропитание расширено |
| **1.2.2** | **13** | + GlazeWM/YASB (как часть Кастомизации, + ViVeTool внутри Кастомизации) |

### Эволюция числа твиков (BAT/PS1/REG/CMD в tweaks/)

| Бэкап | Версия | Файлов в tweaks/ | Каталогов |
|---:|---|---:|---:|
| 1 | 4.0.0-beta | 2 | 1 |
| 50 | (snapshot) | 2 575 | 11 |
| 56 | 1.2.0-beta | 71 | 11 |
| 59 | **1.2.2** | **340** | **11** (основной набор) + JSON-каталоги |

> Полный репозиторий твиков «1200+» хранится в build-артефактах и
> генерируется через `build_*` Python-скрипты. В репозитории оставлены
> только «активные» BAT-файлы + JSON-каталоги.

---

## 🔗 Ссылки

- **GitHub:** [ZikaSVG/Anton-Vampire](https://github.com/ZikaSVG/Anton-Vampire)
- **Telegram:** [@all_tweaker](https://t.me/all_tweaker)
- **Поддержать:** [Tinkoff](https://www.tinkoff.ru/cf/2VBH9zSztcW)
- **Лицензия:** CC BY-NC-SA 4.0

---

*Changelog составлен на основе анализа 53 бэкапов репозитория Anton Vampire.
Если вы нашли неточность — откройте issue на GitHub.*
