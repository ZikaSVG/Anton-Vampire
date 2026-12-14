#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_tabs.py — универсальный генератор *_tabs.json для всех сборок ОС.

Что делает:
  1. Сканирует папку tweaks/ по всем категориям (Оптимизация, Приватность,
     Безопасность, Удобство, Электропитание, Кастомизация).
  2. Для каждой пары (категория × сборка) собирает Root и отмена.
  3. Перед записью нового файла — делает backup старого в tweaks/_backups/.
  4. Все файлы пишет в tweaks/jsons/ (НЕ в корень tweaks/).

Структура на диске (два варианта):

Вариант A — отмена в отдельной папке "отмена":
    tweaks/Оптимизация/XOS-Tweaks/
        ├── Файл1.bat
        ├── Файл2.bat
        └── отмена/
              ├── Вернуть Файл1.bat
              └── Вернуть Файл2.bat

Вариант B — отмена через папку "Возврат" внутри подкатегории:
    tweaks/Электропитание/XOS-Tweaks/
        ├── xOS Power Plan/
        │     ├── Импорт xOS Power Plan.bat
        │     └── Возврат/                 ← это "отмена"
        │           └── Удаление схемы.bat
        └── Настройка USB/
              ├── Отключение телеметрии USB.bat
              └── Возврат/
                    └── Включение телеметрии USB.bat

Формат выходного файла:
    {
      "tabs": {
        "Категория1": {
          "Root":   ["Файл1.bat", "Подпапка\\Файл2.bat"],
          "отмена": ["Вернуть Файл1.bat", "Подпапка\\Вернуть Файл2.bat"]
        }
      }
    }

Куда пишутся файлы (v1.3.0+):
    tweaks/jsons/x_os_power_tabs.json            — новый файл
    tweaks/jsons/_backups/x_os_power_tabs_2026-10-16_08-46_backup.json
                                              — старый (если был)

Запуск из корня проекта:
    python python_utils/build_tabs.py
    python python_utils/build_tabs.py --only xos
    python python_utils/build_tabs.py --dry
"""

import json
import re
import sys
import shutil
import argparse
from pathlib import Path
from datetime import datetime

# ============================================================
# НАСТРОЙКИ
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
TWEAKS_DIR = ROOT / 'tweaks'
OUT_DIR = TWEAKS_DIR / 'jsons'        # ← НОВОЕ: вывод в tweaks/jsons/
BACKUP_DIR = TWEAKS_DIR / '_backups'  # бэкапы старых JSON

CATEGORIES = [
    ("Оптимизация",    ""),
    ("Приватность",    "_privacy"),
    ("Безопасность",   "_security"),
    ("Удобство",       "_comfort"),
    ("Электропитание", "_power"),
    ("Кастомизация",   "_customization"),
]

VALID_EXT = {".bat", ".cmd", ".pow", ".ps1", ".reg", ".exe"}

EXCLUDE_DIRS = {
    ".git", "__pycache__", "node_modules", ".vscode", ".idea",
    "_backups", "_backups_rename", "_backups_translate",
    "jsons", "tabs.json", "descriptions.txt",
}

# Папка для бэкапов внутри tweaks/
BACKUP_DIR_NAME = "_backups"

# Имена папок, которые означают "ОТМЕНА"
CANCEL_DIR_NAMES = {
    "отмена", "отмены", "отменить",
    "возврат", "возвраты", "откат", "откаты",
    "cancel", "revert", "undo",
}


def is_cancel_dir(name: str) -> bool:
    return name.strip().lower() in CANCEL_DIR_NAMES


def timestamp() -> str:
    """2026-10-16_08-46-12"""
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


# ============================================================
# УТИЛИТЫ
# ============================================================

def build_prefix(name: str) -> str:
    """
    XOS-Tweaks        -> x_os
    ReviOS-Tweaks     -> revi_os
    AtlasOS           -> atlas_os
    SystemX-Tweaks    -> system_x
    ImmortalOS-Tweaks -> immortal_os
    MartyFiles-Tweaks -> marty_files
    Igromanoff-Tweaks -> igromanoff
    RapidOS-Tweaks    -> rapid_os
    VainOS-Tweaks     -> vain_os
    SynergyOS-Tweaks  -> synergy_os
    """
    s = re.sub(r"[-_]?Tweaks$", "", name, flags=re.IGNORECASE)
    s = re.sub(r"([a-z])([A-Z])", r"\1_\2", s)
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "_", s).strip("_")
    return s


def is_tweak_file(path: Path) -> bool:
    if not path.is_file():
        return False
    if path.suffix.lower() not in VALID_EXT:
        return False
    if any(part in EXCLUDE_DIRS for part in path.parts):
        return False
    return True


# ============================================================
# СБОР ФАЙЛОВ
# ============================================================

def collect_category(build_dir: Path) -> dict:
    """
    Возвращает:
      {
        "Root":   [ ... пути относительно build_dir ... ],
        "отмена": [ ... пути относительно build_dir, БЕЗ имени cancel-папки ... ]
      }
    """
    root_files = []
    cancel_files = []

    for entry in sorted(build_dir.iterdir()):
        if entry.name in EXCLUDE_DIRS:
            continue

        if entry.is_file() and is_tweak_file(entry):
            root_files.append(entry.name)
        elif entry.is_dir():
            if is_cancel_dir(entry.name):
                # Все файлы из cancel-папки — относительный путь БЕЗ её имени
                for sub in sorted(entry.rglob('*')):
                    if is_tweak_file(sub):
                        rel = sub.relative_to(entry)
                        cancel_files.append(str(rel).replace('/', '\\'))
            else:
                # Подкатегория — собираем файлы и её отмену
                sub_root = []
                sub_cancel = []
                for sub in sorted(entry.rglob('*')):
                    if not is_tweak_file(sub):
                        continue
                    rel = sub.relative_to(entry)
                    rel_str = str(rel).replace('/', '\\')
                    # Проверяем, лежит ли файл внутри cancel-подпапки
                    parts = rel.parts
                    if any(is_cancel_dir(p) for p in parts[:-1]):
                        # Убираем имя cancel-папки из пути
                        cleaned_parts = [p for p in parts if not is_cancel_dir(p)]
                        sub_cancel.append('\\'.join(cleaned_parts))
                    else:
                        sub_root.append(rel_str)

                # Добавляем с префиксом подкатегории
                for f in sub_root:
                    root_files.append(f"{entry.name}\\{f}")
                for f in sub_cancel:
                    cancel_files.append(f"{entry.name}\\{f}")

    return {"Root": root_files, "отмена": cancel_files}


def scan_all_builds(only: str | None = None) -> dict:
    """
    Сканирует все категории × сборки.
    Возвращает:
      {
        "x_os_power_tabs": { "tabs": { "Электропитание": {...} } },
        "revi_os_tabs":    { "tabs": { "Оптимизация": {...} } },
        ...
      }
    """
    result = {}

    for cat_name, suffix in CATEGORIES:
        cat_dir = TWEAKS_DIR / cat_name
        if not cat_dir.is_dir():
            continue

        # Каждая поддиректория — это сборка (XOS-Tweaks, ReviOS, и т.д.)
        for build_dir in sorted(cat_dir.iterdir()):
            if not build_dir.is_dir():
                continue
            if build_dir.name in EXCLUDE_DIRS:
                continue

            prefix = build_prefix(build_dir.name)
            if only and only != prefix:
                continue

            json_key = f"{prefix}{suffix}_tabs"
            data = collect_category(build_dir)

            if json_key not in result:
                result[json_key] = {"tabs": {}}

            result[json_key]["tabs"][cat_name] = data

    return result


# ============================================================
# ЗАПИСЬ
# ============================================================

def write_jsons(built: dict, dry: bool = False):
    """Пишет каждый ключ в tweaks/jsons/<key>.json. С backup старого."""
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)

    written = 0
    skipped = 0

    for json_key, data in sorted(built.items()):
        out_path = OUT_DIR / f"{json_key}.json"

        # Если есть старый — backup
        if out_path.is_file():
            backup_name = f"{json_key}_{timestamp()}_backup.json"
            backup_path = BACKUP_DIR / backup_name
            if not dry:
                shutil.copy2(out_path, backup_path)
            print(f"  backup: {out_path.name} → _backups/{backup_name}")

        # Проверим, не пустой ли результат
        total_files = sum(
            len(cat.get("Root", [])) + len(cat.get("отмена", []))
            for cat in data.get("tabs", {}).values()
        )
        if total_files == 0:
            print(f"  SKIP (empty): {json_key}.json")
            skipped += 1
            continue

        print(f"  WRITE: {out_path.relative_to(ROOT)}  ({total_files} entries)")
        if not dry:
            out_path.write_text(
                json.dumps(data, ensure_ascii=False, indent=2),
                encoding='utf-8'
            )
        written += 1

    return written, skipped


# ============================================================
# MAIN
# ============================================================

def main():
    parser = argparse.ArgumentParser(description='Build all *_tabs.json catalogs')
    parser.add_argument('--only', default=None,
                        help='Build only one prefix (e.g. "xos")')
    parser.add_argument('--dry', action='store_true',
                        help='Dry-run mode (no writes)')
    args = parser.parse_args()

    print('═══════════════════════════════════════════════════════════════════════')
    print(' build_tabs.py')
    print(f'  TWEAKS_DIR = {TWEAKS_DIR}')
    print(f'  OUT_DIR    = {OUT_DIR}')
    print(f'  BACKUP_DIR = {BACKUP_DIR}')
    print(f'  only       = {args.only}')
    print(f'  dry        = {args.dry}')
    print('═══════════════════════════════════════════════════════════════════════')

    print('\n─── 1. Сканирование сборок ───')
    built = scan_all_builds(only=args.only)
    print(f'  Найдено {len(built)} каталогов для записи')

    print('\n─── 2. Запись JSON в tweaks/jsons/ ───')
    written, skipped = write_jsons(built, dry=args.dry)
    print(f'\n  Итог: записано {written}, пропущено {skipped}')

    print('\n═══════════════════════════════════════════════════════════════════════')
    print(' Готово.' if not args.dry else ' Готово (dry-run, ничего не записано).')
    print('═══════════════════════════════════════════════════════════════════════')
    return 0


if __name__ == '__main__':
    sys.exit(main())
