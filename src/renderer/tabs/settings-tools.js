import { toast, Sound } from '../app.js';

/* ============================================================
   Раздел «Утилиты» для вкладки Настройки.

   Показывает все build_*.py + audit_tweaks.py с описаниями
   и возможностью запуска. Стримит stdout/stderr в лог.
   + Очистка осиротевших _extreme_patch_* через Utils/clean_extreme_patch.bat
   ============================================================ */

export function buildToolsSection() {
  const frag = document.createElement('div');

  /* ─── Введение ─── */
  const intro = document.createElement('section');
  intro.className = 'settings-section';
  intro.innerHTML = `
    <h3 class="settings-section-title">🛠 Что это за скрипты</h3>
    <div class="settings-section-body" style="font-size:12px;line-height:1.6">
      <p style="margin:0 0 10px 0">
        Это <b>Python-скрипты</b>, которые автоматически генерируют JSON-файлы для интерфейса.
        Каждый сканирует папки в <code>tweaks/</code> и создаёт <code>*_tabs.json</code> —
        список файлов, категорий и пар «твик ↔ отмена».
      </p>
      <p style="margin:0 0 8px 0"><b>Зачем это нужно:</b></p>
      <ul style="margin:0 0 10px 20px;padding:0">
        <li>Добавил новые твики в папку → запустил скрипт → появились в программе</li>
        <li>Переименовал папку сборки → скрипт обновит пути</li>
        <li>Форкнул проект → одна кнопка пересоберёт всё под твою ФС</li>
        <li>Нашёл баг в твике → исправил .bat → запустил скрипт → готово</li>
      </ul>
      <p style="margin:0 0 6px 0">
        <b>Требования:</b> <b>Python 3.8+</b> в <code>PATH</code>
        (<code>python</code>, <code>python3</code> или <code>py</code>).
      </p>
      <p style="margin:0">
        <b>Аудит</b> — отдельный скрипт: проверяет, что все твики из JSON существуют на диске,
        и находит файлы, которых нет ни в одном JSON (возможно, забыл добавить).
      </p>
    </div>
  `;
  frag.appendChild(intro);

  /* ─── 🛠 Сборка словарей (v1.3.0) ─── */
  const buildDictSection = document.createElement('section');
  buildDictSection.className = 'settings-section';
  buildDictSection.innerHTML = `
    <h3 class="settings-section-title">🛠 Сборка словарей</h3>
    <div class="settings-section-body" style="font-size:12px;line-height:1.6">
      <p style="margin:0 0 10px 0">
        В <b>v1.3.0</b> все <code>build_*.py</code> скрипты теперь пишут в
        <code>tweaks/jsons/</code> (раньше — в корень <code>tweaks/</code>).
        Это разносит генерируемые каталоги и пользовательские твики по разным папкам,
        что упрощает <code>.gitignore</code> и сборку инсталлера.
      </p>

      <p style="margin:0 0 6px 0"><b>Запуск</b></p>
      <pre style="background:var(--md-surface-variant,#1a1a1a);padding:8px 12px;border-radius:6px;overflow-x:auto;margin:0 0 12px 0;font-size:11px"><code>npm run build:tabs
# эквивалент: python python_utils/build_all_tabs.py</code></pre>

      <p style="margin:0 0 6px 0"><b>Что происходит</b></p>
      <ul style="margin:0 0 12px 20px;padding:0">
        <li><code>build_all_tabs.py</code> запускает все <code>build_*.py</code> по очереди.</li>
        <li>Каждый генератор читает структуру <code>tweaks/&lt;категория&gt;/</code>, строит дерево тегов и пишет JSON в <code>tweaks/jsons/</code>.</li>
        <li><code>build_tabs.py</code> (главный генератор) перед перезаписью делает backup старых JSON в <code>tweaks/_backups/&lt;timestamp&gt;/</code>.</li>
        <li>Финальный <code>tweaks/tabs.json</code> — это агрегированный каталог, который грузит <code>src/main/tabs-data.js</code> при старте приложения.</li>
      </ul>

      <p style="margin:0 0 6px 0"><b>npm-скрипты</b></p>
      <table style="width:100%;border-collapse:collapse;font-size:11px;margin:0 0 12px 0">
        <thead>
          <tr style="background:var(--md-surface-variant,#1a1a1a)">
            <th style="text-align:left;padding:6px 8px;border:1px solid #333">Команда</th>
            <th style="text-align:left;padding:6px 8px;border:1px solid #333">Что делает</th>
          </tr>
        </thead>
        <tbody>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run build:tabs</code></td><td style="padding:4px 8px;border:1px solid #333">Собрать все JSON-каталоги</td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run rename:files</code></td><td style="padding:4px 8px;border:1px solid #333">Переименовать файлы твиков по <code>rename_map.py</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run rename:dry</code></td><td style="padding:4px 8px;border:1px solid #333">То же, но без записи на диск (dry-run)</td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run translate:en</code></td><td style="padding:4px 8px;border:1px solid #333">Перевести имена файлов на английский</td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run translate:ru</code></td><td style="padding:4px 8px;border:1px solid #333">Перевести имена файлов на русский</td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run translate:dry</code></td><td style="padding:4px 8px;border:1px solid #333">Dry-run перевода</td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>npm run audit</code></td><td style="padding:4px 8px;border:1px solid #333">Проверить целостность метаданных</td></tr>
        </tbody>
      </table>
    </div>
  `;
  frag.appendChild(buildDictSection);

  /* ─── ✏️ Переименование файлов (v1.3.0) ─── */
  const renameSection = document.createElement('section');
  renameSection.className = 'settings-section';
  renameSection.innerHTML = `
    <h3 class="settings-section-title">✏️ Переименование файлов</h3>
    <div class="settings-section-body" style="font-size:12px;line-height:1.6">
      <p style="margin:0 0 10px 0">
        В <b>v1.3.0</b> <b>293 «плохих» имени файла</b> переименованы на понятный русский
        с расшифровкой аббревиатур. Это решает две проблемы:
      </p>
      <ul style="margin:0 0 12px 20px;padding:0">
        <li>Имена вида <code>1.reg</code>, <code>+fps.reg</code>, <code>Z1ppy 10 ms -INPUTLAG.bat</code> — не информативны.</li>
        <li>Имена с техническим жаргоном вроде <code>Disable Multi Plane Overlay.bat</code> — понятны не всем.</li>
      </ul>

      <p style="margin:0 0 6px 0"><b>Запуск</b></p>
      <pre style="background:var(--md-surface-variant,#1a1a1a);padding:8px 12px;border-radius:6px;overflow-x:auto;margin:0 0 8px 0;font-size:11px"><code>npm run rename:files
# эквивалент: python python_utils/rename_tweak_files.py</code></pre>
      <p style="margin:0 0 12px 0">
        Перед изменениями — автоматический backup в
        <code>tweaks/_backups_rename_&lt;timestamp&gt;/</code>
        (включая все 51 JSON-каталог и <code>descriptions.txt</code>).
      </p>

      <p style="margin:0 0 6px 0"><b>Примеры до / после</b></p>
      <table style="width:100%;border-collapse:collapse;font-size:11px;margin:0 0 12px 0">
        <thead>
          <tr style="background:var(--md-surface-variant,#1a1a1a)">
            <th style="text-align:left;padding:6px 8px;border:1px solid #333;width:50%">Было</th>
            <th style="text-align:left;padding:6px 8px;border:1px solid #333;width:50%">Стало</th>
          </tr>
        </thead>
        <tbody>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>Disable Multi Plane Overlay.bat</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Отключить Multi Plane Overlay (мультиплоскостной оверлей).bat</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>1.reg</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Базовые твики реестра.reg</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>2.reg</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Дополнительные твики реестра.reg</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>+fps.reg</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Повышение FPS.reg</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>-inputlag tweak.reg</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Снижение задержки ввода.reg</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>HPET _ boot tweaks (useplatformclock, disabledynamictick, legacy).bat</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Твики HPET в загрузчике (useplatformclock, disabledynamictick, legacy).bat</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>ИНТУРНУТ.bat</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Внутренние твики.bat</code></td></tr>
          <tr><td style="padding:4px 8px;border:1px solid #333"><code>Z1ppy 10 ms -INPUTLAG.bat</code></td><td style="padding:4px 8px;border:1px solid #333"><code>Снижение задержки ввода до 10 мс.bat</code></td></tr>
        </tbody>
      </table>

      <p style="margin:0 0 6px 0"><b>Как это работает</b></p>
      <ol style="margin:0 0 12px 20px;padding:0">
        <li>Карта переименования — <code>python_utils/rename_map.py</code> (340 записей, словарь <i>старое_имя → новое_имя</i>).</li>
        <li><code>python_utils/rename_tweak_files.py</code> проходит по <code>tweaks/</code> рекурсивно, переименовывает файлы на диске.</li>
        <li>Затем обновляет все 51 JSON-каталог (<code>tweaks/jsons/*.json</code>) — чтобы пути внутри JSON соответствовали новым именам.</li>
        <li>И в конце обновляет <code>tweaks/descriptions.txt</code> — описания привязаны к именам файлов.</li>
      </ol>
      <p style="margin:0">
        💡 <b>Dry-run:</b> <code>npm run rename:dry</code> — покажет, что будет переименовано, без записи на диск.
      </p>
    </div>
  `;
  frag.appendChild(renameSection);

  /* ─── 🌐 Перевод файлов (v1.3.0) ─── */
  const translateSection = document.createElement('section');
  translateSection.className = 'settings-section';
  translateSection.innerHTML = `
    <h3 class="settings-section-title">🌐 Перевод файлов</h3>
    <div class="settings-section-body" style="font-size:12px;line-height:1.6">
      <p style="margin:0 0 10px 0">
        <code>python_utils/translate_tweak_filenames.py</code> — рекурсивно переводит
        имена файлов и папок в <code>tweaks/</code> между русским и английским.
      </p>

      <p style="margin:0 0 6px 0"><b>Возможности</b></p>
      <ul style="margin:0 0 12px 20px;padding:0">
        <li>Перевод <b>только имён файлов и папок</b> (содержимое <code>.bat/.reg/.ps1</code> не трогается).</li>
        <li>Встроенный словарь RU↔EN (без интернета).</li>
        <li>Можно расширить через API (OpenAI/Anthropic/ZAI) — для нестандартных имён.</li>
        <li>Backup перед изменениями в <code>tweaks/_backups_translate_&lt;timestamp&gt;/</code>.</li>
      </ul>

      <p style="margin:0 0 6px 0"><b>Запуск</b></p>
      <pre style="background:var(--md-surface-variant,#1a1a1a);padding:8px 12px;border-radius:6px;overflow-x:auto;margin:0 0 12px 0;font-size:11px"><code>npm run translate:en    # перевести имена на английский
npm run translate:ru    # перевести имена на русский
npm run translate:dry   # dry-run (показать, что будет переведено)</code></pre>

      <p style="margin:0 0 6px 0"><b>Пример</b></p>
      <p style="margin:0 0 4px 0"><b>До:</b></p>
      <pre style="background:var(--md-surface-variant,#1a1a1a);padding:6px 10px;border-radius:4px;overflow-x:auto;margin:0 0 8px 0;font-size:11px"><code>tweaks/Драйверы/Оптимизация Nvidia/Nvidia телеметрия отключение.bat</code></pre>
      <p style="margin:0 0 4px 0"><b>После</b> (<code>translate:en</code>):</p>
      <pre style="background:var(--md-surface-variant,#1a1a1a);padding:6px 10px;border-radius:4px;overflow-x:auto;margin:0;font-size:11px"><code>tweaks/Drivers/Nvidia Optimization/Nvidia telemetry disable.bat</code></pre>
    </div>
  `;
  frag.appendChild(translateSection);

  /* ─── Список скриптов ─── */
  const listSection = document.createElement('section');
  listSection.className = 'settings-section';
  listSection.innerHTML = `<h3 class="settings-section-title">📋 Скрипты</h3>`;

  const listBody = document.createElement('div');
  listBody.className = 'settings-section-body';
  listBody.innerHTML = '<div class="muted" style="padding:8px 0">Загрузка списка…</div>';
  listSection.appendChild(listBody);
  frag.appendChild(listSection);

  /* ─── Лог ─── */
  const logSection = document.createElement('section');
  logSection.className = 'settings-section';

  const logHead = document.createElement('h3');
  logHead.className = 'settings-section-title';
  logHead.textContent = '📟 Лог выполнения';
  logSection.appendChild(logHead);

  const bar = document.createElement('div');
  bar.style.cssText = 'display:flex;align-items:center;gap:6px;margin-bottom:8px';
  bar.innerHTML = `<span class="muted" style="flex:1;font-size:11px" data-role="status">Готово</span>`;

  const clearBtn = document.createElement('button');
  clearBtn.type = 'button';
  clearBtn.className = 'btn';
  clearBtn.style.fontSize = '11px';
  clearBtn.style.padding = '4px 10px';
  clearBtn.textContent = '✕ Очистить';
  bar.appendChild(clearBtn);
  logSection.appendChild(bar);

  const logEl = document.createElement('pre');
  logEl.className = 'fixes-log-body';
  logEl.style.maxHeight = '380px';
  logEl.style.minHeight = '100px';
  logEl.style.borderRadius = '8px';
  logEl.textContent = 'Запусти скрипт — вывод появится здесь…';
  logSection.appendChild(logEl);

  frag.appendChild(logSection);

  /* ─── Очистка временных файлов _extreme_patch_* ─── */
  const cleanupSection = document.createElement('section');
  cleanupSection.className = 'settings-section';
  cleanupSection.innerHTML = `
    <h3 class="settings-section-title">🧹 Очистка временных файлов</h3>
    <div class="settings-section-body" style="font-size:12px;line-height:1.6">
      <p style="margin:0 0 8px 0">
        TweakRunner создаёт рядом с твиками патченные <code>_extreme_patch_*.bat</code>
        и удаляет их после выполнения. Если приложение упало или процесс был убит
        по таймауту — файлы остаются и мусорят папки.
      </p>
      <p style="margin:0">
        Кнопка рекурсивно чистит <code>_extreme_patch_*</code> в <code>src</code>,
        <code>tweaks</code> и <code>%TEMP%</code>.
        Требуется <code>Utils/clean_extreme_patch.bat</code> (рядом с <code>NSudoLG.exe</code>).
      </p>
    </div>
  `;

  const cleanupRow = document.createElement('div');
  cleanupRow.style.cssText = 'display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:10px';

  const cleanupBtn = document.createElement('button');
  cleanupBtn.type = 'button';
  cleanupBtn.className = 'btn';
  cleanupBtn.style.cssText = 'font-size:11px;padding:6px 14px';
  cleanupBtn.textContent = '🧹 Удалить _extreme_patch_*';
  cleanupRow.appendChild(cleanupBtn);

  const cleanupStatus = document.createElement('span');
  cleanupStatus.className = 'muted';
  cleanupStatus.style.fontSize = '11px';
  cleanupRow.appendChild(cleanupStatus);

  cleanupSection.querySelector('.settings-section-body').appendChild(cleanupRow);
  frag.appendChild(cleanupSection);

  cleanupBtn.addEventListener('click', async () => {
    if (!confirm(
      'Удалить все файлы, начинающиеся на «_extreme_patch_», ' +
      'рекурсивно в папках src, tweaks и %TEMP%?'
    )) return;

    Sound.click();
    cleanupBtn.disabled = true;
    cleanupStatus.textContent = '⏳ Запуск…';
    setStatus('▶ clean_extreme_patch.bat…');
    appendLog(`\n=== clean_extreme_patch.bat ===\n`);

    try {
      // Правильное имя API — window.api.tweaks.run (см. preload.js).
      // wait: true → TweakRunner._spawn вернёт { code, out, err }.
      if (typeof window.api?.tweaks?.run !== 'function') {
        throw new Error('window.api.tweaks.run не найден — проверь preload.js');
      }

      const res = await window.api.tweaks.run(
        'Utils/clean_extreme_patch.bat',
        { wait: true }
      );

      if (res?.out) appendLog(res.out, false);
      if (res?.err) appendLog(res.err, true);

      if (res && res.code === 0) {
        Sound.success();
        cleanupStatus.textContent = '✔ Чисто';
        appendLog('\n✅ Готово\n');
        toast('Временные файлы удалены', 'success', 2000);
        setStatus('✅ Очистка — OK');
      } else if (res && res.code === 2) {
        cleanupStatus.textContent = '⚠ Часть файлов не удалена';
        appendLog('\n⚠ Некоторые файлы не удалились (заняты процессом?)\n');
        toast('Не все файлы удалились — см. лог', 'warning', 4000);
        setStatus('⚠ Очистка — частичный успех');
      } else {
        Sound.error();
        cleanupStatus.textContent = '✖ Ошибка (exit ' + (res?.code ?? '?') + ')';
        appendLog(`\n❌ Ошибка очистки (exit ${res?.code ?? '?'})\n`);
        toast('Очистка завершилась с ошибкой: exit ' + (res?.code ?? '?'), 'error', 4000);
        setStatus('❌ Очистка — ошибка');
      }
    } catch (e) {
      Sound.error();
      cleanupStatus.textContent = '✖ ' + e.message;
      appendLog(`\n❌ ${e.message}\n`);
      toast('Не удалось запустить очистку: ' + e.message, 'error', 5000);
      setStatus('❌ Очистка — ошибка');
    } finally {
      cleanupBtn.disabled = false;
      setTimeout(() => { cleanupStatus.textContent = ''; }, 5000);
    }
  });

  /* ─── State ─── */
  let unsub = null;
  let running = false;

  const setStatus = (text) => {
    const el = bar.querySelector('[data-role="status"]');
    if (el) el.textContent = text;
  };

  const appendLog = (text, isErr = false) => {
    if (logEl.textContent.startsWith('Запусти')) logEl.textContent = '';
    logEl.textContent += (isErr ? '⚠ ' : '') + text;
    logEl.scrollTop = logEl.scrollHeight;
  };

  clearBtn.addEventListener('click', () => {
    logEl.textContent = '';
    Sound.click();
  });

  /* ─── Загрузка ─── */
  async function loadScripts() {
    try {
      const list = await window.api.buildTools.list();
      listBody.innerHTML = '';
      for (const s of list) listBody.appendChild(makeRow(s));
    } catch (e) {
      listBody.innerHTML = `<div class="muted" style="padding:8px 0">Ошибка: ${escapeHtml(e.message)}</div>`;
    }
  }

  function makeRow(script) {
    const row = document.createElement('div');
    row.style.cssText = `
      display: flex;
      align-items: flex-start;
      gap: 12px;
      padding: 12px 14px;
      background: color-mix(in srgb, var(--card) 60%, transparent);
      border: 1px solid color-mix(in srgb, var(--border) 30%, transparent);
      border-radius: 10px;
      margin-bottom: 8px;
    `;

    const icon = document.createElement('div');
    icon.textContent = script.icon || '📄';
    icon.style.cssText = 'font-size:24px;line-height:1;flex-shrink:0';

    const info = document.createElement('div');
    info.style.cssText = 'flex:1;min-width:0';

    const badges = [];
    if (script.recommended) {
      badges.push('<span style="background:color-mix(in srgb,var(--success) 20%,transparent);color:var(--success);font-size:9px;padding:1px 6px;border-radius:6px;margin-left:6px;font-weight:700">★ Рекомендуется</span>');
    }
    if (script.audit) {
      badges.push('<span style="background:color-mix(in srgb,var(--warn) 20%,transparent);color:var(--warn);font-size:9px;padding:1px 6px;border-radius:6px;margin-left:6px;font-weight:700">🔍 Проверка</span>');
    }
    if (!script.exists) {
      badges.push('<span style="background:color-mix(in srgb,var(--danger) 20%,transparent);color:var(--danger);font-size:9px;padding:1px 6px;border-radius:6px;margin-left:6px;font-weight:700">⚠ Не найден</span>');
    }

    info.innerHTML = `
      <div style="font-weight:700;font-size:13px;margin-bottom:3px">
        <code style="font-family:var(--font-mono,monospace);font-size:12px">${escapeHtml(script.name)}</code>
        ${badges.join('')}
      </div>
      <div class="muted" style="font-size:11px;line-height:1.5">${escapeHtml(script.desc || '')}</div>
    `;

    const actions = document.createElement('div');
    actions.style.cssText = 'display:flex;flex-direction:column;gap:4px;flex-shrink:0';

    const runBtn = document.createElement('button');
    runBtn.type = 'button';
    runBtn.className = 'btn success';
    runBtn.style.cssText = 'font-size:11px;padding:5px 12px';
    runBtn.textContent = '▶ Запустить';
    runBtn.disabled = !script.exists;
    runBtn.addEventListener('click', () => runScript(script, runBtn));
    actions.appendChild(runBtn);

    // Dry-run для build-скриптов (не для audit, не для all_tabs)
    if (!script.audit && script.id !== 'build_all_tabs') {
      const dryBtn = document.createElement('button');
      dryBtn.type = 'button';
      dryBtn.className = 'btn';
      dryBtn.style.cssText = 'font-size:10px;padding:3px 8px';
      dryBtn.textContent = '🔍 Dry';
      dryBtn.title = 'Показать, что будет записано, без записи';
      dryBtn.disabled = !script.exists;
      dryBtn.addEventListener('click', () => runScript(script, dryBtn, { dry: true }));
      actions.appendChild(dryBtn);
    }

    row.append(icon, info, actions);
    return row;
  }

  async function runScript(script, btn, options = {}) {
    if (running) {
      toast('Уже выполняется другой скрипт', 'warning', 2500);
      return;
    }
    running = true;
    Sound.click();

    const allBtns = listBody.querySelectorAll('button');
    allBtns.forEach(b => { b.disabled = true; });

    const oldText = btn.textContent;
    btn.textContent = '⏳ …';
    setStatus(`▶ ${script.name}${options.dry ? ' (dry-run)' : ''}…`);
    appendLog(`\n=== ${script.name}${options.dry ? ' (dry-run)' : ''} ===\n`);

    try {
      const r = await window.api.buildTools.run(script.name, options);
      if (r.ok) {
        appendLog(`\n✅ Готово\n`);
        toast(`${script.name} — OK`, 'success', 2500);
        Sound.success();
        setStatus(`✅ ${script.name} — OK`);
      } else {
        appendLog(`\n❌ Ошибка (exit ${r.code ?? '?'}): ${r.error || 'неизвестно'}\n`);
        toast(`Ошибка ${script.name}: ` + (r.error || 'exit ' + r.code), 'error', 5000);
        Sound.error();
        setStatus(`❌ ${script.name} — ошибка`);
      }
    } catch (e) {
      appendLog(`\n❌ ${e.message}\n`);
      toast('Ошибка: ' + e.message, 'error', 5000);
      Sound.error();
      setStatus(`❌ ${script.name} — ошибка`);
    } finally {
      running = false;
      btn.textContent = oldText;
      listBody.querySelectorAll('button').forEach(b => { b.disabled = false; });
    }
  }

  /* ─── Стриминг вывода ─── */
  if (typeof window.api.buildTools?.onChunk === 'function') {
    unsub = window.api.buildTools.onChunk((payload) => {
      appendLog(payload.chunk, payload.type === 'err');
    });
  }

  /* ─── Отписка при уходе со вкладки ─── */
  const observer = new MutationObserver(() => {
    if (!document.body.contains(frag)) {
      if (unsub) unsub();
      observer.disconnect();
    }
  });
  setTimeout(() => {
    const parent = frag.parentElement;
    if (parent) observer.observe(parent, { childList: true });
  }, 0);

  loadScripts();
  return frag;
}

function escapeHtml(s) {
  return String(s || '')
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
}