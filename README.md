<p align="center">
  <img src="assets/icon.png" alt="Anton Vampire" width="130" />
</p>

<h1 align="center">🧛 Anton Vampire</h1>

<p align="center">
  <strong>Windows-твикер нового поколения. 1200+ твиков. 13 вкладок. 126 тем. 8 стилей UI.</strong><br/>
  <em>Полностью переписанный наследник All Tweaker (автор оригинала — scode18). Автор Anton Vampire: ZikaSVG.</em>
</p>

<p align="center">
  <a href="https://github.com/ZikaSVG/Anton-Vampire/releases/tag/v1.3.1"><img alt="Version" src="https://img.shields.io/badge/version-1.3.1-brightgreen.svg?style=flat-square" /></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-CC--BY--NC--SA--4.0-blue.svg?style=flat-square" /></a>
  <a href="https://www.electronjs.org/"><img alt="Electron" src="https://img.shields.io/badge/Electron-44-47848F.svg?style=flat-square" /></a>
  <a href="https://nodejs.org/"><img alt="Node.js" src="https://img.shields.io/badge/Node.js-ESM-339933.svg?style=flat-square" /></a>
  <a href="https://t.me/all_tweaker"><img alt="Telegram" src="https://img.shields.io/badge/Telegram-@all__tweaker-26A5E4.svg?style=flat-square" /></a>
  <img alt="Platform" src="https://img.shields.io/badge/platform-Windows%2010%2F11-lightgrey.svg?style=flat-square" />
  <img alt="Tweaks" src="https://img.shields.io/badge/tweaks-1200%2B-ff69b4.svg?style=flat-square" />
</p>

---

## 📥 Скачать v1.3.1

| Тип | Файл | Размер | Ссылка |
|-----|------|--------|--------|
| 🟢 **Setup** | `Anton.Vampire.Setup.1.3.1.exe` | NSIS-инсталлер | [Скачать](https://github.com/ZikaSVG/Anton-Vampire/releases/download/v1.3.1/Anton.Vampire.Setup.1.3.1.exe) |
| 🟣 **Portable** | `Anton.Vampire.Portable.rar` | Распаковать и запустить | [Скачать](https://github.com/ZikaSVG/Anton-Vampire/releases/download/v1.3.1/Anton.Vampire.Portable.rar) |

> 📌 Все сборки требуют **запуск от имени администратора** — без прав твикер не сможет менять реестр, службы и системные настройки.

---

## 🩸 Что это

**Anton Vampire** — это десктопный твикер для Windows 10/11, написанный на Electron 44 и ванильном JavaScript (ES-модули). Это не «очередная кнопка `Optimize`», а полноценный командный центр: 13 тематических вкладок, 1200+ твиков из 11 известных OS-сборок, 8 стилей интерфейса, 120+ тем, встроенный аудитор безопасности, менеджер служб и сетевой монитор.

Это полностью переписанный наследник **All Tweaker** (Python + tkinter, автор оригинала — **[scode18](https://github.com/scode18)** (Nikita Solomon), распространялся под лицензией **MIT**). Старый проект работал, но упирался в ограничения tkinter и Python-дистрибутива — тормозил, плохо рендерил темы, не давал нормального UX. Anton Vampire перерос его по всем фронтам: от рендеринга на Chromium до системы валидации путей, защищающей пользователя от случайной поломки системы. Начиная с v1.3.1 проект снова под **CC BY-NC-SA 4.0** — некоммерческое использование, обязательное указание авторства и распространение производных работ под той же лицензией (в v1.3.0 лицензия временно менялась на GPL-3.0).

---

## ✨ Что нового в 1.3.1

Правки после релиза 1.3.0 + лицензия CC BY-NC-SA 4.0 + выбор места хранения данных Electron. Коротко:

- 📜 **Лицензия → снова CC BY-NC-SA 4.0:** `LICENSE` (официальный текст с creativecommons.org), `package.json`, README и весь сайт переведены с GPL-3.0 обратно.

- 💾 **Хранение данных Electron — на выбор:** `%TEMP%\AntonVampire_userdata` (**по умолчанию** — не засоряет папку программы) или `user_data\electron_userdata` рядом с `.exe`. Переключение — «Настройки → Интерфейс → 💾 Хранение данных Electron», применяется после перезапуска.
- 🗑 **Папка `user_data\temp` удалена** — создавалась при каждом запуске, но никогда не использовалась ни приложением, ни Electron.
- 🩸 **Встроенные фоны 1–4:** новая папка `assets/backgrounds/`, по умолчанию фон `1`; выбор — «Настройки → Обои», кастомные обои по-прежнему можно добавлять и удалять.
- 🔤 **Любой установленный шрифт:** все встроенные шрифты удалены (`fonts.css`, 13 пакетов `@fontsource/*`); в настройках — **выпадающий список со всеми гарнитурами, установленными в Windows** (PowerShell + GDI+, резерв — реестр): клик по полю или ▾ открывает весь список, каждый пункт показан своим шрифтом, ввод — живой поиск, можно и вписать имя вручную.
- 🗳 **Вкладка GlazeWM + YASB удалена целиком** — вкладка, 13 IPC-каналов, API preload, бэкап-папки `user_data/glazewm/` и `user_data/yasb/`, записи в `CONFIG_TARGETS`.
- 🖼 **Логотип на splash-экране больше в 5 раз:** круг 116×116 → 580×580 px, заглушка 🩸 56 → 280 px; единый размер задан во всех 8 стилях оформления.
- 🎨 **+25 тем (итого 126):** новая группа «🩸 Новые тёмные 2.0» — вампирская серия, нейтральные и цветные тёмные темы.
- 📝 **Авторство All Tweaker исправлено:** оригинал — **scode18** (Nikita Solomon), лицензия **MIT**.
- 📦 **Правки кода после 1.3.0 вошли в релиз:** `extreme_data/` → `user_data/`, удалён встроенный антивирусный модуль (ClamAV + Loki), включён подраздел «🛠 Утилиты» в настройках, обновлён сайт.

Полный changelog — в [`CHANGELOG.md`](CHANGELOG.md).

---

## ✨ Что нового в 1.3.0

Релиз 1.3.0 — большой скачок. Вот что важно:

- 🆓 **Лицензия → GPL-3.0.** Можно коммерческое использование, обязательны исходники и авторство.
- 🔒 **Закрыто 10 классов уязвимостей** в IPC-каналах (path traversal, SSRF, command injection и др.).
- 🐍 **`build_tabs.py` полностью переписан** — раньше был закомментирован, теперь рабочий и пишет в `tweaks/jsons/`.
- 🗂 **Все JSON-каталоги переехали** из корня `tweaks/` в `tweaks/jsons/` (51 файл).
- ✏️ **293 файла твиков переименованы** на понятный русский с расшифровкой аббревиатур.
- 🌐 **Перевод имён файлов RU↔EN** через `python_utils/translate_tweak_filenames.py`.
- 🧾 **340 записей в карте переименования** — `python_utils/rename_map.py`.
- ⚙️ **5 новых npm-скриптов:** `build:tabs`, `rename:files`, `rename:dry`, `translate:en`, `translate:ru`, `translate:dry`, `audit`.
- 🦇 **VampireOS** — 14 категорий твиков и 8 планов электропитания.
- ⚡ **ViVeTool 25H2/26H2** — 89 BAT-твиков для управления скрытыми функциями Windows 11.

Полный changelog — в [`CHANGELOG.md`](CHANGELOG.md).

---

## 📜 Лицензия — CC BY-NC-SA 4.0

Начиная с v1.3.1 Anton Vampire распространяется под **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International**. Полный текст — в [`LICENSE`](LICENSE).

**Что это значит на практике:**

| ✅ Можно | ❌ Нельзя |
|---------|----------|
| Делиться — копировать и распространять материал в любом формате | Использовать в коммерческих целях |
| Изменять и создавать производные материалы | Менять лицензию производных работ |
| Распространять изменённые версии (некоммерчески) | Убирать уведомление об авторстве |
| Делать некоммерческий форк | Использовать товарный знак Anton Vampire без разрешения |

Условия: **BY** — указание авторства (ZikaSVG, ссылка на LICENSE); **NC** — только некоммерческое использование; **SA** — производные работы распространяются под той же лицензии.

> В v1.3.0 лицензия временно менялась на GPL-3.0 — с v1.3.1 проект снова под CC BY-NC-SA 4.0.

---

## 🔒 Безопасность v1.3.0

В этом релизе мы прошлись по всему IPC-слою и закрыли 10 классов уязвимостей. Каждая дыра — это потенциальная возможность для вредоносного твика или скомпрометированной веб-страницы (через `webview`) навредить системе. Теперь всё валидируется.

| # | Уязвимость | Где | Фикс |
|---|-----------|-----|------|
| 1 | Path traversal | `tabs:readJson`, `tabs:scanDir`, `tweaks:run`, `tweaks:runCommand` | `safePath()` — резолвит относительно `tweaks/`, режет `..` и абсолютные пути |
| 2 | SSRF | `wallpapers:addFromUrl` | `safeHttpUrl()` — только http/https, запрет localhost, 127.0.0.1, link-local (169.254.*), private (10.*, 192.168.*, 172.16-31.*) |
| 3 | Произвольное удаление файлов | `shell:deleteFile` | Только внутри `user_data/` |
| 4 | Произвольное открытие путей | `shell:openPath` | Только `tweaks/`, `user_data/`, user home |
| 5 | Command injection | `buildTabs:run` через `options.only` | Только `[a-z0-9_-]+` |
| 6 | Command injection | `buildTools:run` через `scriptName` | Только `[a-z0-9_-]+\.py` |
| 7 | Невалидированный IP | `netmon:resolveHost` | `safeIpv4()` — проверка формата и октетов 0–255 |
| 8 | Невалидированный enum | `security:audit` | Только `security/privacy/comfort` |
| 9 | Logger переполнение | `logger:info/warn/error` | Обрезка сообщений до 4000 символов |

> 🧠 Идея проста: твикер выполняет `.bat`-файлы от имени администратора. Любая невалидированная точка входа — это потенциальный RCE. Поэтому в v1.3.0 все входные данные проверяются на границе IPC, а не в логике.

---

## 🚀 Установка одной командой

Открой **cmd** (от имени администратора) и вставь:

```bat
curl -g -k -L -# -o "%temp%\AntonVampire.Setup.exe" "https://github.com/ZikaSVG/Anton-Vampire/releases/download/v1.3.1/Anton.Vampire.Setup.1.3.1.exe" && start "" "%temp%\AntonVampire.Setup.exe"
```

Эта команда скачает NSIS-инсталлер во временную папку и сразу запустит его. Дальше — стандартный мастер установки.

### 🧱 Из исходников

```bash
git clone https://github.com/ZikaSVG/Anton-Vampire.git
cd Anton-Vampire
npm install
npm start          # запуск в dev-режиме
npm run build      # собрать NSIS-инсталлер через electron-builder
```

> Нужен Node.js 18+ и Python 3.10+ (для `python_utils/`).

---

## 🧛 Что внутри — 13 вкладок

Каждая вкладка — это отдельный модуль в `src/renderer/tabs/`. Ленивая подгрузка (`lazy_tabs: true`), тяжёлые вкладки (Security, Services) грузятся по требованию.

| # | Вкладка | Что делает | Файл |
|---|---------|-----------|------|
| 1 | 🏠 **Главная** | Polling CPU/GPU/RAM/диск в реальном времени, сводка по системе | `home.js` |
| 2 | 🛡️ **Безопасность** | 3 аудита (21+14+13 проверок), Firewall, NetMon, HTML-отчёты | `security/` |
| 3 | 🚀 **Автозагрузка** | Папки, реестр, задачи планировщика, службы | `startup.js` |
| 4 | ⚡ **Оптимизация** | 8 источников тегов + вендор-панель + QQNWR (97 файлов!) | `optimization.js` |
| 5 | 🧹 **Очистка** | 12 секций: temp, prefetch, WinSxS, кэши шейдеров (NVIDIA/AMD/Intel/DirectX), DNS, и т.д. | `cleaner/` |
| 6 | ⚜️ **Исправления** | DISM, SFC, CHKDSK, сброс сети, ghost-устройства, фиксы для игр (Valorant, Fortnite, GTA) | `fixes/` |
| 7 | 🎮 **Игровой режим** | 14 планов оптимизации, Power Killer (6 твиков), управление 200+ службами | `game-mode.js` |
| 8 | 🧛 **Вампир (VampireOS)** | 14 категорий твиков, идемпотентный `VampireOS.bat` | `hard-optimization.js` |
| 9 | 🔋 **Электропитание** | Power Killer + таблица планов + разбор `powercfg /q` | `power.js` |
| 10 | ⚙️ **Службы** | Таблица, поиск, бэкап `.reg`, fallback `Start=3` | `services.js` |
| 11 | 🎨 **Кастомизация** | Курсоры + 7 источников + ViVeTool 25H2/26H2 + встроенные фоны | `customization.js` |
| 12 | 📦 **Приложения** | Appx-менеджер, удаление Defender/Edge/OneDrive/WebView2 | `app-uninstaller.js` |
| 13 | ⚙️ **Настройки** | 6 под-вкладок: внешний вид, шрифты, интерфейс, утилиты, обои, о программе | `settings.js`, `settings-tools.js` |

---

## 📦 Твики

Всего **1200+ твиков** в каталоге `tweaks/`. Структура — 11 категорий верхнего уровня, внутри каждой — сборки от известных OS-проектов.

### 📂 Категории

| Категория | Что внутри |
|-----------|-----------|
| **Драйверы** | Драйвера, QQNWR (97 файлов!), мышь, GPU |
| **Кастомизация** | OS-сборки + Windows 25H2/26H2 (ViVeTool) |
| **Оптимизация** | AtlasOS, ReviOS, XOS, ImmortalOS, VainOS, SynergyOS, RapidOS, SystemX, MartyFiles |
| **Приватность** | Telemetry, диагностические данные, реклама |
| **Безопасность** | HardeningKitty (security-аудит) |
| **Удобство** | HardeningKitty (comfort-тоглы) |
| **Электропитание** | 8 схем VampireOS + 80 источников |
| **Службы** | Менеджер служб, бэкапы `.reg` |
| **Удаление** | Removal-твики (Edge, Defender, OneDrive, WebView2, и т.д.) |
| **Главная** | Обновления, бэкап, активаторы |
| **GameMode** | VampireOS + PowerKiller `.bat` |

### 🗂 Источники (OS-сборки)

Внутри `tweaks/Оптимизация/`, `tweaks/Кастомизация/`, `tweaks/Приватность/` лежат сборки от:

- **AtlasOS** — известный gaming-форк Windows
- **ReviOS** — приватность и производительность
- **XOS** / **SOS** / **IMOS** — русскоязычные сборки
- **ImmortalOS** — форк с фокусом на стабильность
- **VainOS** — форк с фокусом на приватность
- **SynergyOS** — гибридный форк
- **RapidOS** — лёгкая сборка
- **SystemX** — system-level твики
- **MartyFiles** — коллекция твиков от Marty
- **Igromanoff** — твикер от Igromanoff
- **HardeningKitty** — security/comfort-аудит (97 проверок)
- **QQNWR** — 97 файлов оптимизации сети и ввода
- **Windows 25H2/26H2** — 89 ViVeTool-твиков

### 📋 Каталоги

- **51 JSON-файл** в `tweaks/jsons/` — каждый описывает вкладку (твики, теги, пути, иконки).
- **`tweaks/tabs.json`** — главный каталог вкладок (генерируется `build_tabs.py`).
- **`tweaks/descriptions.txt`** — 2649 строк с описанием каждого твика на русском.

---

## 🐍 Python-утилиты

11 скриптов в `python_utils/`. Они НЕ нужны для запуска твикера — это инструменты разработки для сборки каталогов, переименования файлов и аудита метаданных.

| Скрипт | Назначение | Что генерирует |
|--------|-----------|---------------|
| `audit_tweaks.py` | Проверка целостности метаданных | Отчёт в stdout |
| `build_all_tabs.py` | Оркестратор всех генераторов | Запускает остальные `build_*.py` |
| `build_apps_json.py` | Генератор apps-каталога | `tweaks/jsons/apps_optimization_tabs.json` |
| `build_drivers_json.py` | Генератор drivers-каталога | `tweaks/jsons/drivers_tabs.json` |
| `build_full_tabs.py` | Расширенный tabs.json | `tweaks/jsons/*_tabs.json` |
| `build_hardening_json.py` | HardeningKitty JSONs | `tweaks/jsons/hardening_kitty_*.json` |
| `build_removal_json.py` | Removal-каталог | `tweaks/jsons/removal_tabs.json` |
| `build_tabs.py` | **Главный генератор OS-сборок** (полностью переписан в v1.3.0!) | `tweaks/jsons/*_tabs.json` + backup в `_backups/` |
| `generate_powerkiller_scripts.py` | Генератор PowerKiller `.bat` | `tweaks/GameMode/PK_*.bat` |
| `generate_vivetool_tweaks.py` | Генератор ViVeTool `.bat` + JSONs | `tweaks/Кастомизация/Windows 25H2/26H2/` + `tweaks/jsons/vivetool_*.json` |
| `rename_map.py` | Карта переименования (340 записей) — **новое в v1.3.0** | Словарь для `rename_tweak_files.py` |
| `rename_tweak_files.py` | Переименование файлов + обновление JSONs — **новое в v1.3.0** | Backup + переименованные файлы |
| `translate_tweak_filenames.py` | Перевод имён RU↔EN — **новое в v1.3.0** | Переведённые имена файлов и папок |

> ⚠️ Скрипты `rename_*` и `translate_*` делают **автоматический backup** перед изменениями — в `tweaks/_backups_rename_<timestamp>/` или `tweaks/_backups_translate_<timestamp>/`. Если что-то пошло не так — можно откатиться.

---

## 🛠 Сборка словарей

В v1.3.0 все `build_*.py` скрипты теперь пишут в `tweaks/jsons/` (раньше — в корень `tweaks/`). Это разносит генерируемые каталоги и пользовательские твики по разным папкам, что упрощает `.gitignore` и сборку инсталлера.

### Запуск

```bash
npm run build:tabs
# эквивалент: python python_utils/build_all_tabs.py
```

### Что происходит

1. `build_all_tabs.py` запускает все `build_*.py` по очереди.
2. Каждый генератор читает структуру `tweaks/<категория>/`, строит дерево тегов и пишет JSON в `tweaks/jsons/`.
3. `build_tabs.py` (главный генератор) перед перезаписью делает backup старых JSON в `tweaks/_backups/<timestamp>/`.
4. Финальный `tweaks/tabs.json` — это агрегированный каталог, который грузит `src/main/tabs-data.js` при старте приложения.

### npm-скрипты

| Команда | Что делает |
|---------|-----------|
| `npm run build:tabs` | Собрать все JSON-каталоги |
| `npm run rename:files` | Переименовать файлы твиков по `rename_map.py` |
| `npm run rename:dry` | То же, но без записи на диск (dry-run) |
| `npm run translate:en` | Перевести имена файлов на английский |
| `npm run translate:ru` | Перевести имена файлов на русский |
| `npm run translate:dry` | Dry-run перевода |
| `npm run audit` | Проверить целостность метаданных |

---

## ✏️ Переименование файлов

В v1.3.0 **293 «плохих» имени файла** переименованы на понятный русский с расшифровкой аббревиатур. Это решает две проблемы:

1. Имена вида `1.reg`, `+fps.reg`, `Z1ppy 10 ms -INPUTLAG.bat` — не информативны.
2. Имена с техническим жаргоном вроде `Disable Multi Plane Overlay.bat` — понятны не всем.

### Запуск

```bash
npm run rename:files
# эквивалент: python python_utils/rename_tweak_files.py
```

Перед изменениями — автоматический backup в `tweaks/_backups_rename_<timestamp>/` (включая все 51 JSON-каталог и `descriptions.txt`).

### Примеры до / после

| Было | Стало |
|------|------|
| `Disable Multi Plane Overlay.bat` | `Отключить Multi Plane Overlay (мультиплоскостной оверлей).bat` |
| `1.reg` | `Базовые твики реестра.reg` |
| `2.reg` | `Дополнительные твики реестра.reg` |
| `+fps.reg` | `Повышение FPS.reg` |
| `-inputlag tweak.reg` | `Снижение задержки ввода.reg` |
| `HPET _ boot tweaks (useplatformclock, disabledynamictick, legacy).bat` | `Твики HPET в загрузчике (useplatformclock, disabledynamictick, legacy).bat` |
| `ИНТУРНУТ.bat` | `Внутренние твики.bat` |
| `Z1ppy 10 ms -INPUTLAG.bat` | `Снижение задержки ввода до 10 мс.bat` |

### Как это работает

1. Карта переименования — `python_utils/rename_map.py` (340 записей, словарь `старое_имя → новое_имя`).
2. `python_utils/rename_tweak_files.py` проходит по `tweaks/` рекурсивно, переименовывает файлы на диске.
3. Затем обновляет все 51 JSON-каталог (`tweaks/jsons/*.json`) — чтобы пути внутри JSON соответствовали новым именам.
4. И в конце обновляет `tweaks/descriptions.txt` — описания привязаны к именам файлов.

> 💡 Dry-run: `npm run rename:dry` — покажет, что будет переименовано, без записи на диск.

---

## 🌐 Перевод файлов

`python_utils/translate_tweak_filenames.py` — рекурсивно переводит имена файлов и папок в `tweaks/` между русским и английским.

### Возможности

- Перевод **только имён файлов и папок** (содержимое `.bat`/`.reg`/`.ps1` не трогается).
- Встроенный словарь RU↔EN (без интернета).
- Можно расширить через API (OpenAI/Anthropic/ZAI) — для нестандартных имён.
- Backup перед изменениями в `tweaks/_backups_translate_<timestamp>/`.

### Запуск

```bash
npm run translate:en    # перевести имена на английский
npm run translate:ru    # перевести имена на русский
npm run translate:dry   # dry-run (показать, что будет переведено)
```

### Пример

**До:**
```
tweaks/Драйверы/Оптимизация Nvidia/Nvidia телеметрия отключение.bat
```

**После (`translate:en`):**
```
tweaks/Drivers/Nvidia Optimization/Nvidia telemetry disable.bat
```

> ⚠️ Перевод не идеален для жаргона (типа `ИНТУРНУТ` → `Внутренние твики`) — такие случаи лучше решать через `rename_map.py`.

---

## 🧛 VampireOS

Личная подсистема твиков от автора. Состоит из идемпотентного `tweaks/GameMode/VampireOS.bat` и 14 категорий твиков, доступных через вкладку **🧛 Вампир**.

### 14 категорий твиков

| # | Категория | Что отключает/меняет |
|---|----------|---------------------|
| 1 | Телеметрия | DiagTrack, dmclient, сбор данных |
| 2 | Обновления | Автообновления, перезагрузки, уведомления |
| 3 | Система/ядро | HPET, динамический тик, Multi-Plane Overlay |
| 4 | Сеть | Nagle, RSS, RSC, TCP-твики |
| 5 | Проводник | Быстрый доступ, галерея, Recent, и т.д. |
| 6 | Мышь | Ускорение, precision, smoothing |
| 7 | Службы | Список «бесполезных» служб |
| 8 | Журналы | Event log, WER, CBS |
| 9 | Прочее | Разное (Game Bar, и т.д.) |
| 10 | Меню «Создать» | Убрать лишние пункты |
| 11 | Уведомления/фон | Прозрачность, обои рабочего стола |
| 12 | Питание | Sleep, hibernate, timeouts |
| 13 | GameMode | Твики для игр |
| 14 | Системные | Memory compression, swap, и т.д. |

### ⚡ 8 планов электропитания

| План | Назначение |
|------|-----------|
| **Balanced Performance** | Сбалансированный — для повседнева |
| **Maximum Performance** | Максимум — для тяжёлых задач |
| **Power Saving** | Экономия — для ноутбуков |
| **NFS Racing** | Для гонок (Need for Speed) |
| **Shooter Low-Latency** | Для шутеров (минимальная задержка ввода) |
| **Minimal Input Lag** | Минимальная задержка ввода |
| **Energetic Death** | Максимальная производительность ценой энергопотребления |
| **Power Killer** | Агрессивное отключение всего лишнего |

> 🧠 Идемпотентность `VampireOS.bat` означает, что его можно запускать сколько угодно раз — результат будет одинаковым. Это важно для безопасного отката.

---

## ⚡ ViVeTool 25H2/26H2

**ViVeTool** (MIT) — утилита от Rafael Rivera для управления скрытыми Feature-on-Demand (FoD) функциями Windows 11. В Anton Vampire она используется для включения/отключения экспериментальных фич 25H2 и 26H2.

### Сборки

| Сборка | Build | BAT-твиков |
|--------|-------|-----------|
| **Windows 11 25H2** | 26200.9278+ | 42 |
| **Windows 11 26H2** | 26300.8493+ | 47 |
| **Итого** | | **89 ViVeTool-твиков** |

### Где лежит

- BAT-твики: `tweaks/Кастомизация/Windows 25H2/` и `tweaks/Кастомизация/Windows 26H2/`
- JSON-каталоги: `tweaks/jsons/vivetool_25h2_tabs.json`, `tweaks/jsons/vivetool_26h2_tabs.json`, `tweaks/jsons/vivetool_customization_tabs.json`
- Исполняемый файл: `Utils/ViVeTool.exe`

### Примеры тегов 25H2/26H2

- Включить новый проводник с табами
- Включить новый Task Manager
- Включить Copilot+ AI функции (где доступно)
- Отключить Recall (если включён)
- Включить новый Settings UI
- И многое другое — всего 89 тегов.

> ⚠️ ViVeTool-твики могут привести к нестабильности — их стоит применять точечно, а не «всё сразу».

---

## ⚙️ Механики

### 7 режимов запуска твиков

`src/main/tweak-runner.js` (класс `TweakRunner`) поддерживает 7 режимов:

| Режим | Как запускает | Когда использовать |
|-------|--------------|-------------------|
| `default` | Обычный `cmd /c` | По умолчанию |
| `no_launcher` | Без обёртки, голая команда | Для специальных твиков |
| `launcher` | Через `Launcher.exe` | Совместимость со старыми сборками |
| `powerrun` | Через `Utils/PowerRun.exe` (от Sordum) | Для твиков, требующих TrustedInstaller |
| `nsudolg` | Через `Utils/NSudoLG.exe` (от M2Team) | Для системных твиков с повышением |
| `minsudo` | Через `Utils/MinSudo.exe` (от M2Team) | Лёгкая альтернатива NSudo |
| `cmd` | Прямой вызов `cmd.exe` | Для быстрых команд |

> ⚙️ Режим по умолчанию настраивается в `settings.json` → `General.tweak_execution_mode`. Значение по умолчанию — `nsudolg`.

### Патчинг .bat

Перед запуском любого `.bat` TweakRunner **патчит** его содержимое:

- ✂️ Вырезает `pause` — чтобы твик не ждал нажатия клавиши.
- ✂️ Вырезает `timeout /t N` — чтобы не было задержек.
- ✂️ Вырезает `choice` — чтобы не было интерактивных запросов.
- 🔄 Заменяет `start X` на `start /b "" X` — чтобы не открывались новые окна.

Это делает твики «молчаливыми» и подходящими для пакетного запуска.

### Стрим вывода

Вывод `.bat` стримится в UI в реальном времени:

1. Пытаемся декодировать как UTF-8.
2. Если не получилось (кракозябры) — fallback на cp866 (русская кодовая страница Windows cmd).
3. Вывод отображается в логе вкладки и пишется в `user_data/logs/`.

### Пары «твик ↔ отмена»

Большинство твиков идут парами: **применить** и **отменить**. В UI это кнопка ↩ рядом с тегом твика.

- ✅ Зелёная кнопка — применить твик.
- ↩ Серая кнопка — отменить (запустить `*_revert.bat` или обратный `.reg`).
- 🔄 При применении твика автоматически подсвечивается его пара.

### 💼 Portable mode

Anton Vampire полностью portable-friendly. Все пользовательские данные — в `user_data/`:

```
user_data/
├── settings.json          ← конфиг
├── logs/                  ← логи
├── backups/               ← бэкапы служб (.reg)
├── reports/               ← HTML-отчёты аудитов
└── netmon/                ← кэш NetMon
```

Данные Chromium/Electron (кэш, сессия, дампы) по умолчанию пишутся в `%TEMP%\AntonVampire_userdata` и не засоряют папку программы. В «Настройки → Интерфейс → 💾 Хранение данных Electron» можно переключить хранение обратно на `user_data\electron_userdata` — тогда всё будет рядом с `.exe` (потребуется перезапуск).

Portable-сборка (`Anton.Vampire.Portable.rar`) — это просто распакованная NSIS-сборка, которая не требует установки. Запускаешь `Anton Vampire.exe` — и всё.

### Защита от дубликатов

При импорте планов (например, в Game Mode) проверяется, не применён ли уже этот план. Если да — пользователь получает предупреждение, а не второй раз применённый тег.

### Безопасный бэкап служб

Перед любым изменением службы TweakRunner делает:

1. Экспорт текущего состояния в `user_data/backups/services_<timestamp>.reg`.
2. Если служба была `Automatic` — fallback-значение `Start=3` (Manual), а не `4` (Disabled). Это позволяет системе запустить службу при необходимости.

---

## 📁 Структура проекта

```
Anton-Vampire/
├── main.js                          ← точка входа Electron
├── preload.js                       ← contextBridge API
├── package.json
├── LICENSE                          ← CC BY-NC-SA 4.0 (с v1.3.1; в v1.3.0 была GPL-3.0)
├── README.md
├── CHANGELOG.md
├── index.html
├── src/
│   ├── main/
│   │   ├── config.js                ← ConfigManager
│   │   ├── logger.js                ← Logger
│   │   ├── tweak-runner.js          ← TweakRunner (7 режимов)
│   │   ├── startup.js               ← StartupManager
│   │   ├── tabs-data.js             ← загрузчик каталогов
│   │   └── customization.js         ← CursorManager и др.
│   ├── renderer/
│   │   ├── app.js
│   │   ├── sections.js
│   │   ├── sidebar.js
│   │   ├── themes.js                ← 126 тем из assets/themes.json
│   │   ├── logger.js
│   │   ├── components/              ← checkbox.js, dropdown.js
│   │   ├── styles/                  ← style-loader.js
│   │   ├── tabs/                    ← 13 вкладок
│   │   │   ├── home.js
│   │   │   ├── security/
│   │   │   ├── optimization.js
│   │   │   ├── cleaner/
│   │   │   ├── fixes/
│   │   │   ├── game-mode.js
│   │   │   ├── hard-optimization.js ← VampireOS
│   │   │   ├── power.js             ← Power Killer + powercfg
│   │   │   ├── services.js          ← менеджер служб
│   │   │   ├── customization.js
│   │   │   ├── app-uninstaller.js
│   │   │   ├── settings.js
│   │   │   ├── settings-tools.js
│   │   │   ├── sources.js
│   │   │   ├── startup.js
│   │   │   ├── power-table.json
│   │   │   ├── services-table.json
│   │   │   └── appx-*.ps1
│   │   └── utils/                   ← icons.js
│   └── styles/                      ← 8 CSS-файлов
│       ├── default.css              ← Material 3
│       ├── pixel.css
│       ├── material3.css            ← Material You
│       ├── kitty.css                ← Pretty Kitty
│       ├── cyberpunk.css            ← Cyberpunk 2077
│       ├── minipunk.css             ← Mini Punk
│       ├── altpunk.css              ← Alt Punk
│       └── materialmini.css         ← Material Mini (default)
├── tweaks/                          ← 1200+ твиков + 51 JSON-каталог
│   ├── jsons/                       ← 51 JSON-каталог
│   ├── GameMode/                    ← VampireOS + PowerKiller .bat
│   ├── Драйверы/
│   ├── Кастомизация/
│   ├── Электропитание/
│   ├── Оптимизация/
│   ├── Приватность/
│   ├── Удобство/
│   ├── Безопасность/
│   ├── Службы/
│   ├── Удаление/
│   ├── Главная/
│   ├── descriptions.txt             ← 2649 строк с описаниями
│   └── tabs.json                    ← Главный каталог вкладок
├── python_utils/                    ← 11 Python-скриптов
├── assets/                          ← themes.json, icon, backgrounds/1-4.png
├── Utils/                           ← 7za.exe, NSudoLG.exe, PowerRun.exe, MinSudo.exe, ViVeTool.exe
├── web/                             ← сайт проекта
├── user_data/                    ← portable user data
└── tools/                           ← convert-icons.ps1, py_to_json.py
```

---

## ⚙️ Конфиг

`user_data/settings.json` — UTF-8, автосохранение с debounce 250 мс. Управляется `ConfigManager` в `src/main/config.js`.

```json
{
  "General": {
    "theme": "catppuccin_mocha",
    "ui_style": "materialmini",
    "visual_effect": "glass",
    "font_heading_latin": "Silkscreen",
    "font_heading_cyr": "JetBrains Mono",
    "font_body_latin": "JetBrains Mono",
    "font_body_cyr": "JetBrains Mono",
    "font_mono": "JetBrains Mono",
    "heading_font_size": 15,
    "body_font_size": 13,
    "heading_font_weight": 700,
    "body_font_weight": 400,
    "corner_radius": 12,
    "ui_density": "comfortable",
    "sidebar_opacity": 40,
    "unified_button_color": true,
    "checkbox_display_mode": "rectangle",
    "checkbox_selection_enabled": true,
    "show_cancel_buttons": true,
    "tweak_execution_mode": "nsudolg",
    "tweak_timeout_ms": 300000,
    "lazy_tabs": true,
    "show_splash": true,
    "preload_heavy_tabs": false,
    "preload_audits": false,
    "security_auto_audit": true,
    "logs_enabled": false,
    "netmon_host_mode": "none",
    "initial_tab": "main",
    "wallpaper_last_dir": ""
  },
  "Window": { "fullscreen": false },
  "Columns": { "default": 3 }
}
```

### Ключевые поля

| Поле | Что значит |
|------|-----------|
| `theme` | Тема из `assets/themes.json` (126 вариантов) |
| `ui_style` | Один из 8 CSS-стилей: `default`, `pixel`, `material3`, `kitty`, `cyberpunk`, `minipunk`, `altpunk`, `materialmini` |
| `visual_effect` | `glass` (Mica/Acrylic), `solid`, `transparent` |
| `tweak_execution_mode` | Один из 7 режимов (см. «Механики») |
| `tweak_timeout_ms` | Таймаут выполнения твика (по умолчанию 5 минут) |
| `lazy_tabs` | Ленивая подгрузка вкладок |
| `security_auto_audit` | Автозапуск аудита безопасности при старте |

---

## 💼 Portable mode

Portable-режим включается автоматически, если приложение запущено из распакованной папки (не из `%ProgramFiles%`). В этом режиме:

- ✅ Все настройки — в `user_data/settings.json` рядом с исполняемым файлом.
- ✅ Логи — в `user_data/logs/`.
- ✅ Бэкапы — в `user_data/backups/`.
- ✅ HTML-отчёты аудитов — в `user_data/reports/`.
- ✅ Кэш NetMon — в `user_data/netmon/`.
- ❌ Ничего не пишется в `%APPDATA%` или реестр (кроме того, что делает сам Windows при запуске).

### Перенос на другой ПК

1. Скопируй папку Anton Vampire целиком (включая `user_data/`).
2. Запусти `Anton Vampire.exe` на новом ПК.
3. Все настройки, темы и логи — на месте.

> 🧠 Portable-сборка удобна для администраторов, которые хотят носить твикер на флешке и применять твики на разных машинах без установки.

---

## 🎨 Добавить свои твики

Anton Vampire поддерживает пользовательские твики. Создай файл в `tweaks/<категория>/` и обнови каталог.

### Пошагово

1. **Создай `.bat`** в соответствующей категории, например:
   ```
   tweaks/Оптимизация/Мои твики/Мой крутой твик.bat
   ```

2. **(Опционально) Создай пару для отмены:**
   ```
   tweaks/Оптимизация/Мои твики/Мой крутой твик (отмена).bat
   ```

3. **Перегенерируй JSON-каталог:**
   ```bash
   npm run build:tabs
   ```
   Это найдёт новый твик и добавит его в соответствующий `*_tabs.json`.

4. **Перезапусти Anton Vampire** — тег появится во вкладке «Оптимизация».

### Формат `.bat`

```bat
@echo off
chcp 65001 >nul
title Мой крутой твик

reg add "HKLM\SOFTWARE\MyTweak" /v "Enabled" /t REG_DWORD /d 1 /f
echo Твик применён.
```

> ⚠️ Не используй `pause`, `timeout`, `choice` — TweakRunner их вырежет, но лучше писать чистый код. Используй `chcp 65001` для UTF-8.

### Свои теги в JSON

Если хочешь полный контроль — отредактируй JSON-каталог напрямую. Формат записи:

```json
{
  "name": "Мой крутой твик",
  "description": "Описание для пользователя",
  "file": "Мой крутой твик.bat",
  "revert": "Мой крутой твик (отмена).bat",
  "tags": ["optimization", "registry"],
  "icon": "⚡"
}
```

---

## 🩺 Troubleshooting

### Твикер не запускается

- **Запуск от имени администратора?** Без прав не получится менять реестр и службы.
- **Windows Defender блокирует?** Добавь папку Anton Vampire в исключения. TweakRunner запускает `.bat` от админа — это типичный триггер для Defender.
- **Битый download?** Скачай заново с [релизов](https://github.com/ZikaSVG/Anton-Vampire/releases), проверь хэш.

### Твики не применяются

- **Проверь `tweak_execution_mode`** в `settings.json` — некоторые твики требуют `nsudolg` или `powerrun`.
- **Посмотри лог** в `user_data/logs/` — там будет полный вывод `.bat`.
- **Проверь кодировку** — `.bat` должен быть в UTF-8 с `chcp 65001` или в cp866.

### Кракозябры в логах

- TweakRunner пытается UTF-8 → cp866 fallback. Если всё равно плохо — открой `.bat` в редакторе, сохрани как UTF-8 with BOM и добавь `chcp 65001 >nul` в начало.

### Службы «сломались» после твиков

1. Открой вкладку **⚙️ Службы**.
2. Нажми **«Восстановить из бэкапа»**.
3. Выбери последний `.reg` из `user_data/backups/`.
4. Перезагрузись.

> 💡 Если служба не запускается даже после восстановления — fallback `Start=3` (Manual) позволяет Windows запустить её по требованию.

### Аудит безопасности показывает ошибки

- Вкладка **🛡️ Безопасность** → кнопка **«Запустить аудит»**.
- После завершения откроется HTML-отчёт в `user_data/reports/`.
- Каждая проверка имеет описание и рекомендацию по исправлению.

---

## ⌨️ Горячие клавиши

| Сочетание | Действие |
|-----------|---------|
| `Ctrl + ,` | Открыть Настройки |
| `Ctrl + L` | Открыть лог |
| `Ctrl + R` | Перезагрузить UI (dev) |
| `Ctrl + Shift + I` | DevTools |
| `F11` | Полноэкранный режим |
| `Esc` | Закрыть модальное окно |
| `Tab` / `Shift+Tab` | Навигация по элементам |
| `Enter` / `Space` | Активировать выбранный тег |
| `1`–`9` | Быстрый переход по вкладкам (если включено в Настройках) |

---

## 🔒 Безопасность

Anton Vampire — это инструмент, который **меняет систему от имени администратора**. Это означает:

### ✅ Что безопасно

- Все IPC-каналы валидируются (см. «Безопасность v1.3.0»).
- Бэкапы служб делаются автоматически.
- `VampireOS.bat` идемпотентен — можно запускать многократно.
- Все твики — обычные `.bat`/`.reg`/`.ps1` — можно прочитать перед запуском.

### ⚠️ Что НЕ безопасно

- Применение «всех твиков сразу» без понимания — можно сломать систему.
- Твики из категории «Удаление» (Defender, Edge, OneDrive) — необратимы без резервной копии системы.
- ViVeTool-твики 25H2/26H2 — экспериментальные, могут привести к нестабильности.
- Твики `Power Killer` — отключают критические функции (логирование, USB power management, и т.д.).

### 🛡 Рекомендации

1. **Создай точку восстановления** перед применением твиков.
2. **Применяй твики группами**, а не все сразу.
3. **Читай описания** в `descriptions.txt` — там 2649 строк с пояснениями.
4. **Делай бэкапы служб** (кнопка во вкладке ⚙️ Службы) перед массовыми изменениями.
5. **Проверяй `.bat`** в редакторе перед запуском — особенно из категории «Удаление».

---

## 📜 Лицензия

```
Anton Vampire — Windows-оптимизатор на Electron.
Copyright (C) 2026 ZikaSVG

Лицензия: CC BY-NC-SA 4.0 (Attribution-NonCommercial-ShareAlike)
Полный официальный текст — в файле LICENSE и на
https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.txt
```

Полный текст — в [`LICENSE`](LICENSE).

> В v1.3.0 лицензия временно менялась на GPL-3.0. С v1.3.1 проект снова под CC BY-NC-SA 4.0: некоммерческое использование, обязательное указание авторства (ZikaSVG), производные работы — под той же лицензией.

---

## ❤️ Благодарности

Anton Vampire стоит на плечах гигантов. Спасибо:

### Оригинальный проект

- **[All Tweaker](https://github.com/scode18/All-Tweaker)** (MIT) — оригинальный твикер от **[scode18](https://github.com/scode18)** (Nikita Solomon), на идеях которого построен Anton Vampire. Telegram: [@all_tweaker](https://t.me/all_tweaker)

### OS-сборки и коллекции твиков

- **[AtlasOS](https://atlasos.net/)** — gaming-форк Windows
- **[ReviOS](https://www.revi.cc/)** — приватность и производительность
- **XOS / SOS / IMOS** — русскоязычные сборки
- **ImmortalOS / VainOS / SynergyOS / RapidOS / SystemX** — форки с разными фокусами
- **MartyFiles** — коллекция твиков от Marty
- **Igromanoff** — твикер и сообщество
- **HardeningKitty** — security-аудит (97 проверок)
- **QQNWR** — 97 файлов оптимизации сети и ввода

### Инструменты

- **[ViVeTool](https://github.com/thebookisclosed/ViVe)** (MIT) — Rafael Rivera, управление скрытыми функциями Windows
- **[7-Zip](https://www.7-zip.org/)** (LGPL) — Igor Pavlov, архивация
- **[NSudo](https://github.com/M2Team/NSudo)** (MIT) — M2Team, запуск от имени TrustedInstaller
- **[PowerRun](https://www.sordum.org/9470/powerrun-1-1/)** (freeware) — Sordum, запуск с системными привилегиями
- **[Electron](https://www.electronjs.org/)** (MIT) — GitHub, фреймворк
- **[electron-builder](https://www.electron.build/)** (MIT) — сборка NSIS-инсталлера

### Иконки

- **[Papirus Icon Theme](https://github.com/PapirusDevelopmentTeam/papirus-icon-theme)** (GPL-3.0) — иконки

### Сообщество

- **Telegram-канал [@all_tweaker](https://t.me/all_tweaker)** — обратная связь, баг-репорты, идеи
- **Все, кто присылал твик-листы, баг-репорты и фидбек** — без вас этого релиза бы не было.

---

## ⚠️ Отказ от ответственности

```
Автор (ZikaSVG) предоставляет Anton Vampire «как есть» (AS IS), без каких-либо
явных или подразумеваемых гарантий. Использование твикера — на ваш риск.

Автор НЕ несёт ответственности за:
- Потерю данных, повреждение системы, нестабильность работы Windows.
- Любые прямые или косвенные убытки, возникшие в результате применения твиков.
- Несовместимость твиков с конкретной версией Windows или железом.

Перед применением твиков РЕКОМЕНДУЕТСЯ:
1. Создать точку восстановления системы (System Restore Point).
2. Сделать резервную копию важных данных.
3. Создать образ системы (например, через Macrium Reflect).

Твики из категорий «Удаление» и «Power Killer» могут быть НЕОБРАТИМЫМИ
без переустановки Windows. Применяйте их с особой осторожностью.
```

Используя Anton Vampire, вы соглашаетесь с этим отказом от ответственности.

---

## 🔗 Ссылки

| Ресурс | Ссылка |
|--------|--------|
| 🐙 GitHub | https://github.com/ZikaSVG/Anton-Vampire |
| 🌐 Homepage | https://ZikaSVG.github.io/Anton-Vampire/web/index.html |
| 📦 Релизы | https://github.com/ZikaSVG/Anton-Vampire/releases |
| 🐛 Issues | https://github.com/ZikaSVG/Anton-Vampire/issues |
| 💬 Telegram | https://t.me/all_tweaker |
| 💰 Поддержать автора | https://www.tinkoff.ru/cf/2VBH9zSztcW |

---

<p align="center">
  <strong>🧛 Anton Vampire</strong><br/>
  <em>Windows-твикер нового поколения. 1200+ твиков. 13 вкладок. 126 тем.</em>
</p>

<p align="center">
  <sub>© 2026 ZikaSVG · v1.3.1 · CC BY-NC-SA 4.0</sub><br/>
  <sub>Made with 🦇 and too much coffee.</sub>
</p>
