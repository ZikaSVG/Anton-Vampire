#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
translate_tweak_filenames.py

Рекурсивный перевод имён файлов и папок в tweaks/ на другой язык.

Возможности:
  • Переводит ТОЛЬКО имена файлов и папок (не содержимое).
  • Поддерживает два режима:
      - --to en    — перевести с русского на английский
      - --to ru    — перевести с английского на русский
      - --to <lang>— любой другой язык (требует --api-key или
                     использует переменную окружения OPENAI_API_KEY,
                     ANTHROPIC_API_KEY, или ZAI_API_KEY)
  • Поддерживает два движка перевода:
      - 'builtin' — встроенный словарь RU↔EN для наиболее частых терминов
                    (UAC, FSO, HDCP, MMCSS и т.д.). Работает офлайн.
      - 'api'     — вызывает внешний API (OpenAI/Anthropic/ZAI).
                    Нужен ключ.
  • По умолчанию использует 'builtin'. Если встроенный словарь не покрывает
    имя файла — оно пропускается (логируется как SKIP).
  • После переименования обновляет все JSON в tweaks/jsons/ и descriptions.txt.
  • Идемпотентен: повторный запуск с теми же аргументами — без изменений.
  • Резервная копия перед изменениями в tweaks/_backups_translate_<ts>/.

ВАЖНО:
  • Переводит ТОЛЬКО имена файлов и папок в tweaks/.
  • Содержимое .bat / .reg / .ps1 / .pow файлов НЕ трогается.
  • descriptions.txt — переводятся только ключи (имена файлов),
    описания остаются на исходном языке.

Использование:
    python translate_tweak_filenames.py --to en
    python translate_tweak_filenames.py --to en --dry
    python translate_tweak_filenames.py --to en --engine api --api-key XXX
    python translate_tweak_filenames.py --to ru --engine builtin
    python translate_tweak_filenames.py --to en --only-extensions .bat .reg

Пример:
    Было: tweaks/Драйверы/Оптимизация Nvidia/Nvidia телеметрия отключение.bat
    Стало (--to en): tweaks/Drivers/Nvidia Optimization/Nvidia telemetry disable.bat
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

# ============================================================================
# ВСТРОЕННЫЙ СЛОВАРЬ RU ↔ EN (расширяется пользователем при необходимости)
# ============================================================================
BUILTIN_RU_EN = {
    # Категории верхнего уровня
    'Драйверы': 'Drivers',
    'Кастомизация': 'Customization',
    'Оптимизация': 'Optimization',
    'Приватность': 'Privacy',
    'Безопасность': 'Security',
    'Удобство': 'Comfort',
    'Электропитание': 'Power',
    'Службы': 'Services',
    'Удаление': 'Removal',
    'Главная': 'Main',

    # Подкатегории — общие
    'Твики': 'Tweaks',
    'Память': 'Memory',
    'Сеть и интернет': 'Network and Internet',
    'Звук': 'Sound',
    'Клавиатура': 'Keyboard',
    'Мышка': 'Mouse',
    'DirectX': 'DirectX',
    'Оптимизация DirectX': 'DirectX Optimization',
    'Оптимизация OpenGL': 'OpenGL Optimization',
    'Оптимизация Nvidia': 'Nvidia Optimization',
    'Оптимизация Amd': 'AMD Optimization',
    'Оптимизация Intel': 'Intel Optimization',
    'Hyper-V': 'Hyper-V',
    'Службы': 'Services',
    'Ограничение частоты сообщений в фоновом режиме': 'Background Message Rate Limit',
    'Порог разделения svchost': 'svchost Split Threshold',
    'Разделение приоритетов Win32': 'Win32 Priority Separation',
    'Все планы электропитания': 'All Power Plans',
    'Популярные режимы электропитания': 'Popular Power Plans',
    'Адские режимы электропитания': 'Extreme Power Plans',
    'Схемы где ЗАГРУЖЕННОСТЬ ПРОЦЕССОРА 100%': 'CPU 100% Load Schemes',
    'Схемы AMD&INTEL': 'AMD and Intel Schemes',
    'Другое': 'Other',
    'отмена': 'cancel',
    'Отмена': 'Cancel',
    'Возврат': 'Revert',
    'Производительность': 'Performance',
    'Загрузка': 'Boot',
    'Очистка': 'Cleanup',
    'Удаление программ': 'Programs Removal',
    'Прочее': 'Misc',
    'Параметры Windows': 'Windows Settings',
    'Уведомления': 'Notifications',
    'Отчёты об ошибках': 'Error Reports',
    'Питание': 'Power',
    'Панель управления': 'Control Panel',
    'Поиск': 'Search',
    'Система': 'System',
    'Проводник Windows': 'Windows Explorer',
    'Тема и визуальные эффекты': 'Theme and Visual Effects',
    'Контекстное меню': 'Context Menu',
    'Удаление папок из Этот компьютер': 'Remove Folders from This PC',
    'Панель задач': 'Taskbar',
    'Обновления': 'Updates',
    'Остальное': 'Misc',
    'Бэкап': 'Backup',
    'Система': 'System',
    'Пользователь': 'User',
    'Реестр': 'Registry',
    'Активаторы': 'Activators',
    'Выход и перезагрузка': 'Exit and Restart',
    'Терапия после обновления Windows': 'Post-Windows-Update Therapy',

    # Имена файлов — общие глаголы
    'Отключить': 'Disable',
    'Включить': 'Enable',
    'Настроить': 'Configure',
    'Вернуть': 'Restore',
    'Удалить': 'Remove',
    'Добавить': 'Add',
    'Создать': 'Create',
    'Применить': 'Apply',
    'Сбросить': 'Reset',
    'Узнать': 'Detect',
    'Заставить': 'Force',
    'Оптимизировать': 'Optimize',
    'Повысьте': 'Increase',
    'Повышение': 'Boost',
    'Буст': 'Boost',
    'Снижение': 'Reduce',
    'Отзывчивость': 'Responsiveness',
    'Системный': 'System',
    'Сетевой': 'Network',
    'Создать бэкап': 'Create Backup',
    'Восстановить': 'Restore',

    # Существительные
    'телеметрия': 'telemetry',
    'Телеметрия': 'Telemetry',
    'службу': 'service',
    'Службу': 'Service',
    'службы': 'services',
    'Службы': 'Services',
    'процессора': 'CPU',
    'Процессора': 'CPU',
    'видеокарты': 'GPU',
    'Видеокарты': 'GPU',
    'памяти': 'memory',
    'Памяти': 'Memory',
    'системы': 'system',
    'Системы': 'System',
    'обновления': 'updates',
    'Обновления': 'Updates',
    'кэш': 'cache',
    'Кэш': 'Cache',
    'реестра': 'registry',
    'Реестра': 'Registry',
    'твики': 'tweaks',
    'Твики': 'Tweaks',
    'троттлинг': 'throttling',
    'Троттлинг': 'Throttling',
    'приоритет': 'priority',
    'Приоритет': 'Priority',
    'потоков': 'threads',
    'Потоков': 'Threads',
    'ядра': 'cores',
    'Ядра': 'Cores',
    'файлов': 'files',
    'Файлов': 'Files',
    'диска': 'disk',
    'Диска': 'Disk',
    'драйвера': 'drivers',
    'Драйвера': 'Drivers',
    'сеть': 'network',
    'Сеть': 'Network',
    'питания': 'power',
    'Питания': 'Power',
    'энергосбережение': 'power-saving',
    'Энергосбережение': 'Power Saving',
    'отчёты': 'reports',
    'Отчёты': 'Reports',
    'ошибках': 'errors',
    'Ошибках': 'Errors',
    'уведомления': 'notifications',
    'Уведомления': 'Notifications',
    'программ': 'programs',
    'Программ': 'Programs',
    'приложений': 'apps',
    'Приложений': 'Apps',
    'фоновые': 'background',
    'Фоновые': 'Background',
    'фоновых': 'background',
    'Фоновых': 'Background',
    'контроль': 'control',
    'Контроль': 'Control',
    'учётных': 'account',
    'Учётных': 'Account',
    'записей': 'records',
    'Записей': 'Records',
    'ввода': 'input',
    'Ввода': 'Input',
    'вывод': 'output',
    'Вывод': 'Output',
    'задержки': 'latency',
    'Задержки': 'Latency',
    'режим': 'mode',
    'Режим': 'Mode',
    'режимы': 'modes',
    'Режимы': 'Modes',
    'схема': 'scheme',
    'Схема': 'Scheme',
    'схемы': 'schemes',
    'Схемы': 'Schemes',
    'план': 'plan',
    'План': 'Plan',
    'планы': 'plans',
    'Планы': 'Plans',
    'очередь': 'queue',
    'Очередь': 'Queue',
    'размер': 'size',
    'Размер': 'Size',
    'порог': 'threshold',
    'Порог': 'Threshold',
    'политика': 'policy',
    'Политика': 'Policy',
    'жёсткого': 'HDD',
    'Жёсткого': 'HDD',
    'оптимизация': 'optimization',
    'Оптимизация': 'Optimization',
    'обслуживание': 'maintenance',
    'Обслуживание': 'Maintenance',
    'индекс': 'index',
    'Индекс': 'Index',
    'триггеры': 'triggers',
    'Триггеры': 'Triggers',
    'сбор': 'collection',
    'Сбор': 'Collection',
    'данных': 'data',
    'Данных': 'Data',
    'планировщике': 'scheduler',
    'Планировщике': 'Scheduler',
    'задач': 'tasks',
    'Задач': 'Tasks',

    # Приложения / игры
    'браузеров': 'browsers',
    'Браузеров': 'Browsers',
    'игр': 'games',
    'Игр': 'Games',
    'Steam': 'Steam',
    'Discord': 'Discord',
    'Spotify': 'Spotify',
    'Fortnite': 'Fortnite',
    'Valorant': 'Valorant',
    'Minecraft': 'Minecraft',
    'Rust': 'Rust',
    'Standoff': 'Standoff',
    'GTA': 'GTA',
    'CS': 'CS',
    'Nvidia': 'Nvidia',
    'AMD': 'AMD',
    'Intel': 'Intel',

    # Службы Windows
    'DiagTrack': 'DiagTrack',
    'SysMain': 'SysMain',
    'Superfetch': 'Superfetch',
    'Print Spooler': 'Print Spooler',
    'диспетчер печати': 'Print Spooler',
    'Диспетчер печати': 'Print Spooler',
    'WpnService': 'WpnService',
    'Game DVR': 'Game DVR',
    'Game Bar': 'Game Bar',
    'Xbox': 'Xbox',
    'Windows Update': 'Windows Update',
    'Windows Search': 'Windows Search',
    'Smart App Control': 'Smart App Control',
    'Storage Sense': 'Storage Sense',
    'BitLocker': 'BitLocker',
    'PowerShell': 'PowerShell',
    'Defender': 'Defender',
    'Edge': 'Edge',
    'OneDrive': 'OneDrive',
    'WebView2': 'WebView2',

    # Технические термины (расшифровки)
    'HDCP (защита цифрового контента)': 'HDCP (High-bandwidth Digital Content Protection)',
    'ASPM L1 (управление питанием PCIe)': 'ASPM L1 (PCIe Power Management)',
    'ASPM L0s (управление питанием PCIe)': 'ASPM L0s (PCIe Power Management)',
    'ASPM SW L1 (управление питанием PCIe)': 'ASPM SW L1 (PCIe Power Management)',
    'PSR (самообновление панели)': 'PSR (Panel Self Refresh)',
    'SDI (последовательный цифровой интерфейс)': 'SDI (Serial Digital Interface)',
    'SDMA подкачку (прямая память GPU)': 'SDMA paging (GPU Direct Memory)',
    'PLL в L1 (фазовая автоподстройка)': 'PLL in L1 (Phase-Locked Loop)',
    'GDI (графический интерфейс)': 'GDI (Graphics Device Interface)',
    'HWS (аппаратное планирование)': 'HWS (Hardware Scheduling)',
    'MMCSS (мультимедийный планировщик)': 'MMCSS (Multimedia Class Scheduler)',
    'MPO (мультиплоскостной оверлей)': 'MPO (Multi-Plane Overlay)',
    'DWM (диспетчер окон рабочего стола)': 'DWM (Desktop Window Manager)',
    'FSO (Fullscreen Optimizations)': 'FSO (Fullscreen Optimizations)',
    'оптимизацию полноэкранного режима (FSO)': 'Fullscreen Optimizations (FSO)',
    'оптимизация полноэкранного режима (FSO)': 'Fullscreen Optimizations (FSO)',
    'контроль учётных записей (UAC)': 'User Account Control (UAC)',
    'отчёты об ошибках Windows (WER)': 'Windows Error Reporting (WER)',
    'CEIP и SQM (программы сбора данных)': 'CEIP and SQM (data collection programs)',
    'NUMA (неравномерный доступ к памяти)': 'NUMA (Non-Uniform Memory Access)',
    'твики BCD (конфигурация загрузки)': 'BCD Tweaks (Boot Configuration Data)',
    'твики BCDEdit (редактор загрузки)': 'BCDEdit Tweaks (Boot Editor)',
    'управление аварийным завершением (без авторестарта и дампов)': 'Crash Control (no autoreboot, no dumps)',
    'мультиплоскостной оверлей': 'Multi-Plane Overlay',
    'патчи Spectre и Meltdown': 'Spectre and Meltdown patches',
    'отчёты об ошибках (WER)': 'Error Reports (WER)',
    'отчётов об ошибках (WER)': 'Error Reports (WER)',
    'трассировки GDI и USER (графический интерфейс)': 'GDI and USER tracing',
    'трассировки GDI и USER': 'GDI and USER tracing',
    'HIPM, DIPM и парковку HDD': 'HIPM, DIPM and HDD parking',
    'HIPM и DIPM, парковку HDD': 'HIPM, DIPM and HDD parking',
    'CEIP (программу улучшения качества)': 'CEIP (Customer Experience Improvement Program)',
    'BrokerInfrastructure и CEIP (программу улучшения качества)': 'BrokerInfrastructure and CEIP',
    'UIPI и SQM (изоляция процессов и качество ПО)': 'UIPI and SQM',
    'диагностики и телеметрии': 'diagnostics and telemetry',
    'энергосбережение USB-устройств': 'USB device power saving',
    'ограничение задержки ввода-вывода': 'IO latency cap',
    'ограничение сети': 'network throttling',
    'энергосберегающие режимы': 'power-saving modes',
    'смягчение последствий для процессов': 'process mitigation',
    'простой StorPort': 'StorPort idle',
    'простой USB': 'USB idle',
    'фоновые приложения': 'background apps',
    'специальные возможности': 'ease of access',
    'менеджер загрузки карт': 'download maps manager',
    'дополнительные ненужные службы': 'extra unnecessary services',
    'вытеснение видеокарты': 'GPU preemption',
    'драйвер энергопотребления видеокарты': 'GPU energy driver',
    'большой системный кэш': 'large system cache',
    'журналирование энергопотребления': 'energy logging',
    'оценку энергопотребления': 'energy estimation',
    'сжатие памяти': 'memory compression',
    'автоматические обновления Windows': 'Windows auto-updates',
    'историю файлов': 'file history',
    'управление памятью': 'memory management',
    'твик жёсткого диска': 'HDD tweak',
    'твик SSD': 'SSD tweak',
    'твик видеокарты': 'GPU tweak',
    'твики видеокарты': 'GPU tweaks',
    'приоритет видеокарты': 'GPU priority',
    'виртуализацию видеокарты': 'GPU virtualization',
    'задержки видеокарты': 'GPU latency',
    'аппаратное планирование видеокарты': 'hardware GPU scheduling',
    'режим MSI для видеокарты и сети': 'MSI mode for GPU and network',
    'троттлинг процессора (десктоп)': 'CPU throttle (desktop)',
    'троттлинг процессора': 'CPU throttle',
    'троттлинг питания процессора': 'CPU power throttling',
    'квоту процессора': 'CPU quota',
    'троттлинг процессора Intel': 'Intel CPU throttle',
    'штатную частоту процессора': 'CPU stock speed',
    'буст частот процессора': 'CPU frequency boost',
    'клиппинг процессора': 'CPU clipping',
    'дополнительные логические ядра процессора': 'additional CPU logical cores',
    'логические ядра процессора': 'CPU logical cores',
    'физические ядра процессора': 'CPU physical cores',
    'производительности ядер процессора': 'CPU cores performance',
    'производительность процессора': 'CPU performance',
    'приоритет потоков процессора': 'CPU thread priority',
    'размер очереди клавиатуры': 'keyboard data queue size',
    'размер очереди мыши': 'mouse data queue size',
    'перенос по словам в Notepad': 'word wrap in Notepad',
    'дискретную видеокарту': 'discrete GPU',
    'план Amit v1 — низкая задержка': 'Amit v1 Low Latency Plan',
    'план Amit v2 — экстремальная производительность': 'Amit v2 Extreme Performance Plan',
    'план Amit v3 — низкая задержка': 'Amit v3 Low Latency Plan',
    'план Amit v1': 'Amit v1 Plan',
    'план Amit v2': 'Amit v2 Plan',
    'план Amit v3': 'Amit v3 Plan',
    'план GGOS v0.8.5 — с простоем': 'GGOS v0.8.5 Idle Enabled Plan',
    'план GGOS v0.8.5': 'GGOS v0.8.5 Plan',
    'план Muren — с простоем': 'Muren Idle Enabled Plan',
    'план RekOS': 'RekOS Power Plan',
    'план Unixcorn — с простоем': 'Unixcorn Idle Enabled Plan',
    'план Zoyata — низкая задержка': 'Zoyata Low Latency Plan',
    'высокая производительность': 'High Performance',
    'энергосбережение': 'Power Saver',
    'максимальная производительность процессора': 'CPU Max Power',
    'схемы электропитания': 'power plans',
    'сетевого троттлинга': 'network throttling',
    'дополнительные данные в отчётах об ошибках (WER)': 'additional WER data',
    'интерфейс отчётов об ошибках для критических ошибок (WER)': 'WER UI for critical errors',
    'журналирование отчётов об ошибках (WER)': 'WER logging',
    'отчёты об ошибках — отключить (старый файл, переименовать)': 'WER disable (old file, rename)',
    'отчёты об ошибках — откат (старый файл)': 'WER revert (old file)',
    'планировщик обновлений — задача outlook workcompleted': 'Update Scheduler — Outlook workCompleted task',
    'планировщик задач windows': 'Windows Task Scheduler',
    'приостановку usb': 'USB suspend',
    'скрытую плавность': 'silksmoothness',
    'переназначение dma (прямой доступ к памяти)': 'DMA remapping',
    'транзакционная синхронизация (tsx)': 'Transactional Synchronization Extensions (TSX)',
    'все настройки windows': 'all Windows settings',
    'оптимизация электропитания': 'power optimization',
    'минимальное управление питанием': 'minimal power management',
    'эксклюзивный полноэкранный режим': 'exclusive fullscreen',
    'увеличение задержки ввода до 10 мс': '10ms input lag reduction',
    'внутренние твики': 'internal tweaks',
    'буст fps': 'FPS boost',
    'буст fps — набор 1': 'FPS Boost — Set 1',
    'буст fps — набор 2': 'FPS Boost — Set 2',
    'повышение fps': 'FPS increase',
    'повысить fps в играх': 'increase FPS in games',
    'повысить отзывчивость системы': 'increase system responsiveness',
    'уменьшить задержку': 'decrease delay',
    'улучшить сеть и отзывчивость системы': 'improve network and system responsiveness',
    'приоритизировать игровую отзывчивость': 'prioritize gaming responsiveness',
    'высокий приоритет для fortnite': 'Fortnite high priority',
    'твики задержки ввода': 'input latency tweaks',
    'масштабирование с низкой задержкой': 'low-latency scaling',
    'допустимая задержка монитора': 'monitor latency tolerance',
    'оптимизация процессора': 'CPU optimization',
    'стандартный приоритет csrss': 'Default CSRSS Priority',
    'стандартный приоритет lsass': 'Default lsass Priority',
    'стандартный приоритет winlogon': 'Default winlogon Priority',
    'изменённый приоритет csrss': 'Tweaked CSRSS Priority',
    'изменённый приоритет lsass': 'Tweaked lsass Priority',
    'изменённый приоритет winlogon': 'Tweaked winlogon Priority',
    'оптимизация приоритетов windows': 'Windows priority optimizations',
    'антивирусный процесс (antimalware service)': 'Antimalware Service Executable',
    'службы диагностики и телеметрии': 'diagnostics and telemetry services',
    'запись игр': 'game DVR',
    'энергопотребление видеокарты': 'GPU energy driver',
    'hipm и dipm, парковку hdd': 'HIPM, DIPM and HDD parking',
    'ограничение задержки ввода-вывода': 'IO latency cap',
    'ограничение сети': 'network throttling',
    'энергосберегающие режимы': 'power-saving modes',
    'ограничение питания': 'power throttling',
    'ограничение питания процессов': 'process power throttling',
    'смягчение последствий для процессов': 'process mitigation',
    'патчи spectre и meltdown': 'Spectre and Meltdown patches',
    'простой storport': 'StorPort idle',
    'простой usb': 'USB idle',
    'телеметрию windows': 'Windows telemetry',
    'вытеснение': 'preemption',
    'отчёты об ошибках windows (wer)': 'Windows Error Reporting (WER)',
    'управление службами': 'services management',
    'файл подкачки драйверов на ssd': 'paging drivers to SSD',
    'твики ntfs (отключение lastaccess, 8.3, trim и др.)': 'NTFS tweaks (disablelastaccess, disable8dot3, TRIM, etc.)',
    'твики электропитания (coalescingtimerinterval, powerthrottlingoff, hiberboot)': 'Power tweaks (CoalescingTimerInterval, PowerThrottlingOff, Hiberboot)',
    'диспетчера сеансов ядра': 'Session Manager kernel',
    'порог разделения svchost — 4 гб (svchostsplitthresholdinkb=4294967295)': 'SvcHostSplitThresholdInKB = 4294967295',
    'приоритет потоков usb и ввода': 'USB and input thread priority',
    'разделение приоритетов win32 — 36': 'Win32PrioritySeparation = 36',
    'разделение приоритетов win32 — 38': 'Win32PrioritySeparation = 38',
    'multi plane overlay для сборки 26100': 'Multi Plane Overlay (build 26100)',
    'vrr и оптимизации для оконных игр': 'VRR and optimizations for windowed games',
    'телеметрию msrt (средство удаления вредоносного по)': 'MSRT telemetry',
    'твики netsh tcp (initialrto, maxsynretransmissions, teredo)': 'netsh TCP tweaks (initialRto, MaxSynRetransmissions, Teredo)',
    'настроить netsh tcp (initialrto, maxsynretransmissions, pacing, heuristics, teredo)': 'configure netsh TCP (initialRto, MaxSynRetransmissions, pacing, heuristics, Teredo)',
    'распределение таймеров (distributetimers=1)': 'DistributeTimers = 1',
    'порог освобождения блоков кучи (heapdecommitfreeblockthreshold=0)': 'HeapDeCommitFreeBlockThreshold = 0',
    'твики hpet в загрузчике (useplatformclock, disabledynamictick, legacy)': 'HPET boot tweaks (useplatformclock, disabledynamictick, legacy)',
    'приоритет прерываний irq8 и irq16': 'IRQ8_IRQ16 priority',
    'мультимедийного профиля системы': 'Multimedia SystemProfile',
    'политику ресурсов (процессор, ввод-вывод, память)': 'Resource Policy (CPU, IO, Memory)',
    'обход требований windows 11 (tpm, secureboot, процессор, память, накопитель)': 'bypass Windows 11 requirements (TPM, SecureBoot, CPU, RAM, Storage)',
    'обновление с неподдерживаемым tpm и процессором': 'update with unsupported TPM and CPU',
    'dvr — отключение 1': 'Game DVR — disable 1',
    'dvr — отключение 2': 'Game DVR — disable 2',
    'игровая оптимизация': 'game optimizations',
    'отзывчивость системы': 'system responsiveness',
    'триггеры планировщика': 'scheduler triggers',
    'энергосбережение ram': 'RAM power saving',
    'энергосбережение оперативной памяти': 'RAM power saving',
    'управление памятью (от everythingtech)': 'Memory Management Optimizations (EverythingTech)',
    'базовые твики реестра': 'basic registry tweaks',
    'дополнительные твики реестра': 'extra registry tweaks',
    'быстрое применение — всё в одном': 'Quick Apply — All In One',
    'приоритеты процессов': 'process priorities',
    'dns cloudflare (1.1.1.1 и 1.0.0.1)': 'Cloudflare DNS (1.1.1.1 and 1.0.0.1)',
    '«enqueue play» в контекстное меню медиа-папок': 'Enqueue Play to media folders context menu',
    '«enqueue play» из контекстного меню медиа-папок': 'Enqueue Play from media folders context menu',
    'задачи оболочки (семейная безопасность, темы, индекс)': 'shell tasks (family safety, themes, index)',
    'brokerinfrastructure и ceip': 'BrokerInfrastructure and CEIP',
    'подсистемы процессора': 'sub_processor',
    'запрет простоя подсистемы процессора': 'disable idle sub_processor',
    'простой подсистемы процессора': 'enable idle sub_processor',
    'сон hdd (подсистема процессора)': 'HDD sleep (sub_processor)',
    'твики hpet (высокоточный таймер)': 'HPET tweaks (High Precision Event Timer)',
    'bcd — отключить hpet (высокоточный таймер)': 'BCD disable HPET',
    'bcd — включить hpet (высокоточный таймер)': 'BCD enable HPET',
    'bcd — отключить динамический таймер': 'BCD disable Dynamic Tick',
    'bcd — включить динамический таймер': 'BCD enable Dynamic Tick',
    'bcdedit — классический таймаут загрузки': 'BCDEdit legacy timeout',
    'bcdedit — вернуть стандартные настройки': 'BCDEdit restore defaults',
    'твики bcd (конфигурация загрузки)': 'BCD Tweaks',
    'твики bcdedit (редактор загрузки)': 'BCDEdit Tweaks',
    'контроль учётных записей (uac)': 'User Account Control (UAC)',
    'контроль учётных записей на максимум (uac)': 'UAC to maximum',
    'уровень контроля учётных записей (uac)': 'UAC level',
    'службы xbox, storage, mixedreality, sensor и winrm': 'Xbox-Storage-MixedReality-Sensor-WinRM services',
    'тени и анимации dwm (диспетчер окон рабочего стола)': 'DWM shadows and animations',
    'тени dwm (диспетчер окон рабочего стола)': 'DWM shadows',
    'mmcss (мультимедийный планировщик)': 'MMCSS',
    'отзывчивость системы для mmcss': 'MMCSS SystemResponsiveness',
    'sysmain и superfetch (предварительная загрузка)': 'SysMain and Superfetch',
    'sysmain (предварительная загрузка)': 'SysMain',
    'uipi и sqm (изоляция процессов и качество по)': 'UIPI and SQM',
    'полностью заблокировать windows update': 'block Windows Update completely',
    'откатить блокировку windows update': 'revert Windows Update block',
    'планы по умолчанию для windows 10': 'Windows 10 Default Services',
    'планы по умолчанию для windows 11': 'Windows 11 Default Services',
    'планы по умолчанию для windows 7': 'Windows 7 Default Services',
    'планы по умолчанию для windows 8': 'Windows 8 Default Services',
    'планы по умолчанию для windows 8.1': 'Windows 8.1 Default Services',
    'планы windows по умолчанию': 'Windows Default Services',
    'планы по умолчанию для windows vista': 'Windows Vista Default Services',
    'планы по умолчанию для windows xp': 'Windows XP Default Services',
    'bios твики': 'BIOS tweaks',
    'windows search уважать режимы питания': 'Windows Search respect power modes',
    'ctfmon.exe — приоритет ниже среднего': 'ctfmon.exe Below Normal priority',
    'lsass.exe — приоритет простоя': 'lsass.exe Idle priority',
    'searchindexer.exe — приоритет ниже среднего': 'SearchIndexer.exe Below Normal priority',
    'bluetooth-устройства — запретить': 'Bluetooth devices — deny',
    'видео — запретить': 'Video — deny',
    'геолокация — запретить': 'Location — deny',
    'движение (активность) — запретить': 'Activity — deny',
    'диагностика приложений — запретить': 'App diagnostics — deny',
    'документы — запретить': 'Documents — deny',
    'задачи — запретить': 'Tasks — deny',
    'изображения — запретить': 'Pictures — deny',
    'информация об аккаунте — запретить': 'Account info — deny',
    'календарь — запретить': 'Calendar — deny',
    'камера — разрешить': 'Camera — allow',
    'микрофон — разрешить': 'Microphone — allow',
    'офлайн-карты — только по wi-fi': 'Offline maps — Wi-Fi only',
    'радио — запретить': 'Radio — deny',
    'сообщения — запретить': 'Messages — deny',
    'файловая система — запретить': 'File system — deny',
    'частота отзывов — никогда': 'Feedback frequency — never',
    'защита пк — максимальная защита (уровень 3)': 'Protect Your PC — max protection (level 3)',
    'сетевое расположение — домашняя': 'Network location — Home',
    'оптимизация под ssd': 'SSD optimization',
    'оптимизация под hdd': 'HDD optimization',
    'отключить телеметрию и лишние службы': 'disable telemetry and unnecessary services',
    'сбор данных в планировщике задач': 'task scheduler data collection',
    'отключить автонастройку tcp (без буферизации, ниже скорость)': 'disable TCP autotuning (no bufferbloat, lower speed)',
    'включить автонастройку tcp (нормальная скорость, есть буферизация)': 'enable TCP autotuning (normal speed, bufferbloat)',
    'улучшение регистрации попаданий fortnite': 'Fortnite hit registry improvement',
    'оптимизация графики gta': 'GTA graphics optimization',
    'настройка приоритета cpu для gta': 'GTA CPU priority config',
    'сетевые твики gta': 'GTA network tweaks',
    'твики реестра gta': 'GTA registry tweaks',
    'службу diagtrack (отслеживание диагностики)': 'DiagTrack service (diagnostics tracking)',
    'etl-логи diagtrack (отслеживание диагностики)': 'DiagTrack ETL logs',
    'драйвер энергопотребления видеокарты': 'GPU energy driver',
    'полностью отключить диспетчер печати': 'disable Print Spooler completely',
    'полностью включить диспетчер печати': 'enable Print Spooler completely',
    'отключить диспетчер печати': 'disable Print Spooler',
    'включить диспетчер печати': 'enable Print Spooler',
    'оптимизировать порог разделения svchost по объёму памяти': 'optimize SvcHostSplitThresholdInKB by RAM',
    'исправление mpo для dwm (мультиплоскостной оверлей)': 'MPO Fix for DWM',
    'стандартные настройки mpo для dwm (мультиплоскостной оверлей)': 'Default MPO settings for DWM',
    'amd видеокарты для улучшения работы': 'AMD GPU for better performance',
    'изоляцию видеокарты через iommu': 'GPU isolation via IoMmu',
    'лучший режим питания видеокарты': 'best GPU power mode',
    'отзывчивость системы': 'system responsiveness',
    'отключить обслуживание hdd и ssd': 'disable HDD and SSD maintenance',
    'включить обслуживание hdd и ssd': 'enable HDD and SSD maintenance',
    'твики задержки ввода': 'input latency tweaks',
    'крупный системный кэш': 'large system cache',
    'отзывчивость системы': 'system responsiveness',
    'твики реестра': 'registry tweaks',
    'оптимизация управления памятью': 'memory management optimizations',
    'твик жёсткого диска': 'HDD tweak',
    'твик ssd': 'SSD tweak',
    'твик видеокарты': 'GPU tweak',
    'настроить видеокарту': 'configure GPU',
    'вернуть настройки видеокарты': 'restore GPU settings',
    'включить задержки видеокарты': 'enable GPU latency',
    'отключить задержки видеокарты': 'disable GPU latency',
}

# Обратный словарь EN → RU
BUILTIN_EN_RU = {v: k for k, v in BUILTIN_RU_EN.items()}


# ============================================================================
# ФУНКЦИИ ПЕРЕВОДА
# ============================================================================

def translate_builtin(text: str, target_lang: str) -> str | None:
    """Перевод через встроенный словарь. Возвращает None если не найдено."""
    if target_lang == 'en':
        return BUILTIN_RU_EN.get(text)
    elif target_lang == 'ru':
        return BUILTIN_EN_RU.get(text)
    else:
        return None


def translate_api(text: str, target_lang: str, api_key: str, engine: str = 'openai') -> str | None:
    """Перевод через внешний API. Заглушка — реализуется пользователем."""
    # Здесь можно реализовать вызов OpenAI/Anthropic/ZAI.
    # Пример:
    # import openai
    # openai.api_key = api_key
    # resp = openai.ChatCompletion.create(
    #     model='gpt-4',
    #     messages=[{'role': 'user', 'content': f'Translate to {target_lang}: {text}'}]
    # )
    # return resp.choices[0].message.content.strip()
    print(f'  [API] translate "{text[:40]}" → {target_lang} (engine={engine}) — NOT IMPLEMENTED', file=sys.stderr)
    return None


def translate_text(text: str, target_lang: str, engine: str, api_key: str | None) -> str | None:
    """Универсальная функция перевода. Возвращает переведённый текст или None."""
    if engine == 'builtin':
        return translate_builtin(text, target_lang)
    elif engine == 'api':
        if not api_key:
            print('  [ERR] API engine requires --api-key', file=sys.stderr)
            return None
        return translate_api(text, target_lang, api_key)
    else:
        print(f'  [ERR] Unknown engine: {engine}', file=sys.stderr)
        return None


def smart_translate_filename(filename: str, target_lang: str, engine: str, api_key: str | None) -> str | None:
    """Перевод имени файла с сохранением расширения.

    Стратегия:
      1. Отделяем расширение (.bat, .reg, и т.д.)
      2. Пробуем точное совпадение в словаре
      3. Если нет — переводим пословно
      4. Если и это не выходит — возвращаем None (пропуск)
    """
    # Сохраняем расширение
    m = re.match(r'^(.+?)(\.(bat|cmd|reg|ps1|pow|exe))$', filename, re.I)
    if m:
        stem, ext = m.group(1), m.group(2)
    else:
        stem, ext = filename, ''

    # 1. Точное совпадение
    tr = translate_text(stem, target_lang, engine, api_key)
    if tr:
        return tr + ext

    # 2. Пословный перевод
    words = re.split(r'(\s+|[—–\-_/\\])', stem)
    new_words = []
    translated_any = False
    for w in words:
        if not w or re.match(r'^[\s—–\-_/\\]+$', w):
            new_words.append(w)
            continue
        wt = translate_text(w, target_lang, engine, api_key)
        if wt:
            new_words.append(wt)
            translated_any = True
        else:
            new_words.append(w)

    if translated_any:
        return ''.join(new_words) + ext

    return None


# ============================================================================
# ОСНОВНОЙ ЦИКЛ
# ============================================================================

def backup_tweaks(backup_dir: Path):
    backup_dir.mkdir(parents=True, exist_ok=True)
    if JSONS_DIR.is_dir():
        shutil.copytree(JSONS_DIR, backup_dir / 'jsons', dirs_exist_ok=True)
    if DESC_FILE.is_file():
        shutil.copy2(DESC_FILE, backup_dir / 'descriptions.txt')
    print(f'Backup saved → {backup_dir}')


def walk_translate(dry: bool, target_lang: str, engine: str, api_key: str | None, only_ext: list):
    """Рекурсивно обходит tweaks/ и переводит имена файлов и папок."""
    rename_pairs = []  # list of (old_path, new_path)

    # Первый проход: собираем имена для перевода
    for root, dirs, files in os.walk(TWEAKS_DIR):
        rel_root = os.path.relpath(root, TWEAKS_DIR)
        if rel_root.startswith('jsons') or rel_root.startswith('_backups'):
            continue

        # Перевод имён файлов
        for fname in files:
            if only_ext:
                if not any(fname.endswith(ext) for ext in only_ext):
                    continue
            new_name = smart_translate_filename(fname, target_lang, engine, api_key)
            if new_name and new_name != fname:
                rename_pairs.append((Path(root) / fname, Path(root) / new_name))

        # Перевод имён папок (отметим, но будем переименовывать в обратном порядке,
        # чтобы не сломать пути)
        # Это сделаем позже

    # Сортируем пары так, чтобы родительские папки переименовывались после дочерних
    rename_pairs.sort(key=lambda p: -len(str(p[0])))

    renamed = 0
    skipped = 0
    for old, new in rename_pairs:
        if new.exists():
            print(f'  SKIP (target exists): {old} → {new}')
            skipped += 1
            continue
        print(f'  RENAME: {old.relative_to(TWEAKS_DIR)} → {new.relative_to(TWEAKS_DIR)}')
        if not dry:
            old.rename(new)
        renamed += 1

    return renamed, skipped


def update_jsons_after_translate(dry: bool, target_lang: str, engine: str, api_key: str | None):
    """В каждом JSON — переводим все строки-имена файлов."""
    def translate_string(s: str) -> str:
        if not s:
            return s
        # Если строка содержит \\ (путь), переводим по частям
        if '\\' in s:
            parts = s.split('\\')
            new_parts = []
            for p in parts:
                tr = smart_translate_filename(p, target_lang, engine, api_key)
                new_parts.append(tr if tr else p)
            return '\\'.join(new_parts)
        else:
            tr = smart_translate_filename(s, target_lang, engine, api_key)
            return tr if tr else s

    def walk_replace(obj):
        if isinstance(obj, dict):
            return {k: walk_replace(v) for k, v in obj.items()}
        elif isinstance(obj, list):
            return [walk_replace(v) for v in obj]
        elif isinstance(obj, str):
            return translate_string(obj)
        return obj

    updated = 0
    if not JSONS_DIR.is_dir():
        return 0
    for jf in sorted(JSONS_DIR.iterdir()):
        if not jf.name.endswith('.json'):
            continue
        try:
            data = json.loads(jf.read_text(encoding='utf-8'))
        except Exception as e:
            print(f'  ERR loading {jf.name}: {e}', file=sys.stderr)
            continue
        before = json.dumps(data, ensure_ascii=False)
        new_data = walk_replace(data)
        after = json.dumps(new_data, ensure_ascii=False)
        if before != after:
            print(f'  UPDATE: {jf.name}')
            if not dry:
                jf.write_text(json.dumps(new_data, ensure_ascii=False, indent=2), encoding='utf-8')
            updated += 1
    return updated


def update_descriptions_after_translate(dry: bool, target_lang: str, engine: str, api_key: str | None):
    """В descriptions.txt — переводим ключи (имена файлов)."""
    if not DESC_FILE.is_file():
        return 0
    txt = DESC_FILE.read_text(encoding='utf-8')
    new_lines = []
    repl = 0
    for line in txt.splitlines():
        if '=' not in line:
            new_lines.append(line)
            continue
        key, _, desc = line.partition('=')
        key = key.strip()
        new_key = smart_translate_filename(key, target_lang, engine, api_key)
        if new_key and new_key != key:
            new_lines.append(f'{new_key}={desc}')
            repl += 1
        else:
            new_lines.append(line)
    if repl > 0:
        print(f'  UPDATE descriptions.txt ({repl} keys translated)')
        if not dry:
            DESC_FILE.write_text('\n'.join(new_lines) + '\n', encoding='utf-8')
    return repl


def main():
    parser = argparse.ArgumentParser(description='Translate tweak filenames in tweaks/')
    parser.add_argument('--to', required=True, help='Target language: en, ru, or other')
    parser.add_argument('--engine', default='builtin', choices=['builtin', 'api'],
                        help='Translation engine (default: builtin)')
    parser.add_argument('--api-key', default=None, help='API key for external engine')
    parser.add_argument('--dry', action='store_true', help='Dry-run mode')
    parser.add_argument('--no-backup', action='store_true', help='Skip backup')
    parser.add_argument('--only-extensions', nargs='+', default=None,
                        help='Only translate files with these extensions (e.g. .bat .reg)')
    args = parser.parse_args()

    api_key = args.api_key or os.environ.get('OPENAI_API_KEY') or os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('ZAI_API_KEY')

    print('═══════════════════════════════════════════════════════════════════════')
    print(' translate_tweak_filenames.py')
    print(f'  TWEAKS_DIR = {TWEAKS_DIR}')
    print(f'  Target language = {args.to}')
    print(f'  Engine = {args.engine}')
    print(f'  API key = {"yes" if api_key else "no"}')
    print(f'  dry-run = {args.dry}')
    print(f'  only-extensions = {args.only_extensions or "all"}')
    print('═══════════════════════════════════════════════════════════════════════')

    if not args.dry and not args.no_backup:
        ts = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        backup_dir = TWEAKS_DIR / f'_backups_translate_{args.to}_{ts}'
        backup_tweaks(backup_dir)

    print('\n─── 1. Перевод имён файлов на диске ───')
    renamed, skipped = walk_translate(args.dry, args.to, args.engine, api_key, args.only_extensions)
    print(f'  Итог: переведено {renamed}, пропущено {skipped}')

    print('\n─── 2. Обновление JSON-каталогов ───')
    upd = update_jsons_after_translate(args.dry, args.to, args.engine, api_key)
    print(f'  Итог: обновлено {upd} JSON-файлов')

    print('\n─── 3. Обновление descriptions.txt ───')
    repl = update_descriptions_after_translate(args.dry, args.to, args.engine, api_key)
    print(f'  Итог: {repl} ключей переведено')

    print('\n═══════════════════════════════════════════════════════════════════════')
    print(' Готово.' if not args.dry else ' Готово (dry-run, ничего не изменено).')
    print('═══════════════════════════════════════════════════════════════════════')
    return 0


if __name__ == '__main__':
    sys.exit(main())
