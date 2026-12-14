#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rename_tweak_files.py

Переименование файлов твиков в папке tweaks/ и обновление всех
каталогов JSON + файла descriptions.txt.

Принципы:
  1. Читает карту переименования из rename_map.py (RENAME_MAP).
  2. Рекурсивно обходит tweaks/ и переименовывает файлы на диске.
  3. Для каждого JSON в tweaks/jsons/ — заменяет все вхождения старых имён
     на новые (как в путях с \\, так и в чистых именах).
  4. В descriptions.txt — заменяет ключи "имяфайла=описание".
  5. Все действия логируются. При --dry-run только показывает что будет сделано.
  6. Перед изменениями делает backup в tweaks/_backups_rename_<timestamp>/.
  7. Идемпотентен: повторный запуск ничего не ломает (если старых имён уже нет).

Использование:
    python rename_tweak_files.py             # применить
    python rename_tweak_files.py --dry       # показать что будет сделано
    python rename_tweak_files.py --no-backup # без резервной копии
"""

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TWEAKS_DIR = ROOT / 'tweaks'
JSONS_DIR = TWEAKS_DIR / 'jsons'
DESC_FILE = TWEAKS_DIR / 'descriptions.txt'

sys.path.insert(0, str(ROOT / 'python_utils'))
from rename_map import RENAME_MAP


def log(msg, *, dry=False, prefix=''):
    flag = '[DRY] ' if dry else ''
    print(f'{prefix}{flag}{msg}')


def backup_tweaks(backup_dir: Path):
    """Копирует tweaks/jsons/ и descriptions.txt в backup_dir."""
    backup_dir.mkdir(parents=True, exist_ok=True)
    # JSONs
    if JSONS_DIR.is_dir():
        shutil.copytree(JSONS_DIR, backup_dir / 'jsons', dirs_exist_ok=True)
    # descriptions
    if DESC_FILE.is_file():
        shutil.copy2(DESC_FILE, backup_dir / 'descriptions.txt')
    log(f'Backup saved → {backup_dir}')


def rename_files_on_disk(dry: bool = False):
    """Рекурсивно обходит tweaks/ и переименовывает файлы согласно RENAME_MAP."""
    # Build a map: old_basename → new_full_relative_path (only those without \\)
    # And separately: paths with \\ — we handle them by joining with baseDir from JSONs later
    direct_map = {}  # old_base -> new_base (only basename, no subfolder)
    for old, new in RENAME_MAP.items():
        if '\\' not in old:
            direct_map[old] = new

    renamed_count = 0
    skipped_count = 0

    for root, dirs, files in os.walk(TWEAKS_DIR):
        # Skip jsons/ and _backups/
        rel_root = os.path.relpath(root, TWEAKS_DIR)
        if rel_root.startswith('jsons') or rel_root.startswith('_backups'):
            continue

        for fname in files:
            if fname in direct_map:
                old_path = Path(root) / fname
                new_name = direct_map[fname]
                new_path = Path(root) / new_name
                if old_path == new_path:
                    continue
                if new_path.exists():
                    log(f'SKIP (target exists): {old_path} → {new_path}', dry=dry, prefix='  ')
                    skipped_count += 1
                    continue
                log(f'RENAME: {rel_root}/{fname} → {new_name}', dry=dry, prefix='  ')
                if not dry:
                    old_path.rename(new_path)
                renamed_count += 1

    return renamed_count, skipped_count


def update_jsons(dry: bool = False):
    """В каждом JSON-файле заменяет строки-имена согласно RENAME_MAP."""

    def walk_replace(obj):
        if isinstance(obj, dict):
            return {k: walk_replace(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [walk_replace(v) for v in obj]
        elif isinstance(obj, str):
            return replace_in_string(obj)
        return obj

    def replace_in_string(s: str) -> str:
        """Заменяет в строке все вхождения старых имён на новые.
        Учитывает как чистые имена файлов, так и пути с \\.
        """
        # Точечное совпадение: если строка полностью = old, вернуть new
        if s in RENAME_MAP:
            return RENAME_MAP[s]

        # Иначе: попробовать заменить подстроки (для путей с подпапками,
        # которые в JSON хранятся как "Подпапка\\Файл.bat")
        # Сортируем ключи по длине (от длинных к коротким), чтобы корректно
        # обрабатывать случаи когда короткое имя — подстрока длинного.
        for old in sorted(RENAME_MAP.keys(), key=len, reverse=True):
            if old in s:
                s = s.replace(old, RENAME_MAP[old])
        return s

    updated_files = 0
    total_replacements = 0

    if not JSONS_DIR.is_dir():
        log('No tweaks/jsons/ directory found', prefix='  ')
        return 0, 0

    for jf in sorted(JSONS_DIR.iterdir()):
        if not jf.name.endswith('.json'):
            continue
        try:
            data = json.loads(jf.read_text(encoding='utf-8'))
        except Exception as e:
            log(f'ERR loading {jf.name}: {e}', prefix='  ')
            continue

        # Подсчитаем число замен до walk
        before_str = json.dumps(data, ensure_ascii=False)
        new_data = walk_replace(data)
        after_str = json.dumps(new_data, ensure_ascii=False)

        if before_str != after_str:
            # Count rough replacements
            repl_count = sum(1 for old in RENAME_MAP if old in before_str and old not in after_str)
            log(f'UPDATE: {jf.name} ({repl_count} replacements)', dry=dry, prefix='  ')
            if not dry:
                jf.write_text(json.dumps(new_data, ensure_ascii=False, indent=2), encoding='utf-8')
            updated_files += 1
            total_replacements += repl_count

    return updated_files, total_replacements


def update_descriptions(dry: bool = False):
    """Обновляет descriptions.txt: заменяет ключи имяфайла=описание."""
    if not DESC_FILE.is_file():
        log('No descriptions.txt found', prefix='  ')
        return 0

    txt = DESC_FILE.read_text(encoding='utf-8')
    new_lines = []
    repl_count = 0

    for line in txt.splitlines():
        if '=' not in line:
            new_lines.append(line)
            continue
        # Разделяем только по первому =
        key, _, desc = line.partition('=')
        key = key.strip()
        if key in RENAME_MAP:
            new_key = RENAME_MAP[key]
            new_lines.append(f'{new_key}={desc}')
            log(f'DESC: {key} → {new_key}', dry=dry, prefix='  ')
            repl_count += 1
        else:
            # Может быть, ключ содержит подстроку — попробуем заменить
            new_key = key
            for old in sorted(RENAME_MAP.keys(), key=len, reverse=True):
                if old in new_key:
                    new_key = new_key.replace(old, RENAME_MAP[old])
            if new_key != key:
                new_lines.append(f'{new_key}={desc}')
                repl_count += 1
            else:
                new_lines.append(line)

    if repl_count > 0:
        log(f'UPDATE descriptions.txt ({repl_count} keys renamed)', dry=dry, prefix='  ')
        if not dry:
            DESC_FILE.write_text('\n'.join(new_lines) + '\n', encoding='utf-8')

    return repl_count


def main():
    parser = argparse.ArgumentParser(description='Rename tweak files + update JSONs + descriptions.txt')
    parser.add_argument('--dry', action='store_true', help='Только показать что будет сделано')
    parser.add_argument('--no-backup', action='store_true', help='Не делать backup')
    args = parser.parse_args()

    print('═══════════════════════════════════════════════════════════════════════')
    print(' rename_tweak_files.py')
    print(f'  TWEAKS_DIR = {TWEAKS_DIR}')
    print(f'  JSONS_DIR = {JSONS_DIR}')
    print(f'  DESC_FILE = {DESC_FILE}')
    print(f'  Entries in RENAME_MAP = {len(RENAME_MAP)}')
    print(f'  dry-run = {args.dry}')
    print('═══════════════════════════════════════════════════════════════════════')

    if not args.dry and not args.no_backup:
        ts = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        backup_dir = TWEAKS_DIR / f'_backups_rename_{ts}'
        backup_tweaks(backup_dir)

    print('\n─── 1. Переименование файлов на диске ───')
    renamed, skipped = rename_files_on_disk(dry=args.dry)
    print(f'  Итог: переименовано {renamed}, пропущено {skipped}')

    print('\n─── 2. Обновление JSON-каталогов ───')
    updated_jsons, total_repl = update_jsons(dry=args.dry)
    print(f'  Итог: обновлено {updated_jsons} JSON-файлов, {total_repl} замен')

    print('\n─── 3. Обновление descriptions.txt ───')
    desc_repl = update_descriptions(dry=args.dry)
    print(f'  Итог: {desc_repl} ключей переименовано')

    print('\n═══════════════════════════════════════════════════════════════════════')
    print(' Готово.' if not args.dry else ' Готово (dry-run, ничего не изменено).')
    print('═══════════════════════════════════════════════════════════════════════')
    return 0


if __name__ == '__main__':
    sys.exit(main())
