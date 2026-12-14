// src/renderer/tabs/glazewm-yasb.js

import { toast, Sound } from '../app.js';

function h(tag, props = {}, children = []) {
  const n = document.createElement(tag);
  if (props.cls) n.className = props.cls;
  if (props.text != null) n.textContent = props.text;
  if (props.html != null) n.innerHTML = props.html;
  if (props.style) Object.assign(n.style, props.style);
  if (props.on) for (const [k, v] of Object.entries(props.on)) n.addEventListener(k, v);
  for (const c of children) n.appendChild(c);
  return n;
}

function btn(label, onClick, variant) {
  return h('button', {
    cls: 'btn' + (variant ? ' ' + variant : ''),
    text: label,
    style: { padding: '6px 12px', cursor: 'pointer' },
    on: { click: onClick }
  });
}

const DISTRO_ICONS = [
  { g: '\uf303', n: 'Arch' }, { g: '\uf31b', n: 'Ubuntu' },
  { g: '\uf313', n: 'NixOS' }, { g: '\uf319', n: 'Qubes' },
  { g: '\uf30a', n: 'Fedora' }, { g: '\uf30c', n: 'Linux' },
  { g: '\uf17c', n: 'Windows' }, { g: '\uf179', n: 'Apple' },
  { g: '\uf30d', n: 'Debian' }, { g: '\uf312', n: 'Mint' },
  { g: '\uf30e', n: 'Gentoo' }, { g: '\uf315', n: 'PopOS' },
  { g: '\uf018', n: 'House' }, { g: '\uf015', n: 'Home' }
];

const W_INFO = {
  home: { icon: '🏠', name: 'Home' }, clock: { icon: '🕐', name: 'Clock' },
  volume: { icon: '🔊', name: 'Volume' }, media: { icon: '🎵', name: 'Media' },
  systray: { icon: '▤', name: 'Systray' }, notifications: { icon: '🔔', name: 'Notifications' },
  cpu: { icon: '🧠', name: 'CPU' }, memory: { icon: '💾', name: 'Memory' },
  gpu: { icon: '🎮', name: 'GPU' }, battery: { icon: '🔋', name: 'Battery' },
  weather: { icon: '☀', name: 'Weather' }, power_menu: { icon: '⏻', name: 'Power Menu' },
  wallpapers: { icon: '🖼', name: 'Wallpapers' }, config_edit: { icon: '⌨', name: 'Quick Launch' },
  'hardware-grouper': { icon: '📊', name: 'Grouper' }, glazewm_workspaces: { icon: '🗂', name: 'Workspaces' },
  glazewm_prev_workspace: { icon: '◀', name: 'Prev WS' }, glazewm_next_workspace: { icon: '▶', name: 'Next WS' },
  glazewm_tiling_direction: { icon: '⇆', name: 'Tiling' }, glazewm_binding_mode: { icon: '🎛', name: 'Binding' },
  glazewm_toggle_tiling: { icon: '⏸', name: 'Toggle Tiling' }
};

const ADDABLE = ['notifications', 'battery', 'weather', 'systray', 'cpu', 'memory', 'gpu', 'active-window', 'custom'];

/* ============================================================
   НОВЫЙ ПАРСЕР (читает любой формат)
   ============================================================ */
function parseWidgets(yamlText) {
  const result = { left: [], center: [], right: [] };
  const lines = yamlText.split('\n');

  let widgetsIdx = -1;
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*widgets:\s*$/.test(lines[i])) { widgetsIdx = i; break; }
  }
  if (widgetsIdx === -1) return result;

  const widgetsIndent = lines[widgetsIdx].match(/^\s*/)[0].length;

  for (const zone of ['left', 'center', 'right']) {
    let zoneIdx = -1;
    for (let i = widgetsIdx + 1; i < lines.length; i++) {
      if (new RegExp(`^\\s*${zone}:\\s*(.*)$`).test(lines[i])) { zoneIdx = i; break; }
    }
    if (zoneIdx === -1) continue;

    const line = lines[zoneIdx];
    const match = line.match(new RegExp(`^\\s*${zone}:\\s*(.*)$`));
    const after = match ? match[1].trim() : '';

    // 1. Однострочный массив: center: ["media"]
    if (after.startsWith('[') && after.endsWith(']')) {
      const inner = after.slice(1, -1);
      const m = inner.match(/"([^"]*)"|'([^']*)'/g);
      if (m) result[zone] = m.map(x => x.replace(/^["']|["']$/g, ''));
      continue;
    }

    // 2. Многострочный массив (как у тебя)
    for (let i = zoneIdx + 1; i < lines.length; i++) {
      const l = lines[i];
      if (!l.trim()) continue;
      const indent = l.match(/^\s*/)[0].length;
      if (indent <= widgetsIndent) break; // конец блока widgets

      if (new RegExp(`^\\s*(left|center|right):`).test(l)) break; // началась другая зона

      const m = l.match(/"([^"]*)"|'([^']*)'/g);
      if (m) {
        result[zone].push(...m.map(x => x.replace(/^["']|["']$/g, '')));
      }
    }
  }
  return result;
}

function replaceWidgetsBlock(yamlText, widgets) {
  const lines = yamlText.split('\n');
  let start = -1;
  for (let i = 0; i < lines.length; i++) {
    if (/^\s*widgets:\s*$/.test(lines[i])) { start = i; break; }
  }
  if (start === -1) return yamlText;

  const baseIndent = lines[start].match(/^\s*/)[0].length;
  let end = lines.length;
  for (let i = start + 1; i < lines.length; i++) {
    const l = lines[i];
    if (!l.trim()) continue;
    const indent = l.match(/^\s*/)[0].length;
    if (indent <= baseIndent) { end = i; break; }
  }

  const pad = ' '.repeat(baseIndent + 2);
  const pad2 = ' '.repeat(baseIndent + 4);
  const pad3 = ' '.repeat(baseIndent + 6);

  let newBlock = `${' '.repeat(baseIndent)}widgets:\n`;
  for (const zone of ['left', 'center', 'right']) {
    newBlock += `${pad}${zone}:\n`;
    newBlock += `${pad2}[\n`;
    for (const item of (widgets[zone] || [])) {
      newBlock += `${pad3}"${item}",\n`;
    }
    newBlock += `${pad2}]\n`;
  }

  const before = lines.slice(0, start).join('\n');
  const after = lines.slice(end).join('\n');
  return before + '\n' + newBlock + after;
}

/* ============================================================
   ГЛАВНЫЙ РЕНДЕР
   ============================================================ */
export async function renderGlazeYasbTab(container) {
  container.innerHTML = '';
  if (!window.api?.yasb) {
    container.appendChild(h('div', { cls: 'settings-section', text: 'window.api.yasb не найден.' }));
    return;
  }

  container.appendChild(h('div', { style: { display: 'flex', justifyContent: 'space-between', marginBottom: '16px' } }, [
    h('h2', { text: '🪟 GlazeWM + YASB', style: { margin: 0, color: 'var(--accent)' } }),
    h('div', { style: { display: 'flex', gap: '8px' } }, [
      btn('🔄 Обновить', () => renderGlazeYasbTab(container)),
      btn('📂 extreme_data', async () => { try { await window.api.extremeData.openFolder(); } catch (e) { toast(e.message, 'error'); } })
    ])
  ]));

  const tGlaze = h('button', { text: 'GlazeWM', style: tabStyle() });
  const tYasb  = h('button', { text: 'YASB', style: tabStyle() });
  container.appendChild(h('div', { style: { display: 'flex', gap: '4px', marginBottom: '12px' } }, [tGlaze, tYasb]));
  const host = h('div');
  container.appendChild(host);

  let tab = 'yasb';
  function switchTab(t) {
    tab = t;
    Object.assign(tGlaze.style, t === 'glaze' ? tabActive() : tabStyle());
    Object.assign(tYasb.style, t === 'yasb' ? tabActive() : tabStyle());
    host.innerHTML = '';
    if (t === 'glaze') drawGlaze(host);
    else drawYasb(host);
  }
  tGlaze.addEventListener('click', () => switchTab('glaze'));
  tYasb.addEventListener('click', () => switchTab('yasb'));

  async function drawGlaze(root) {
    const text = await window.api.glazewm.readConfig();
    if (!text) { root.appendChild(h('div', { cls: 'settings-section', text: 'Файл GlazeWM не найден.' })); return; }
    const ta = h('textarea', { style: { width: '100%', minHeight: '450px', padding: '12px', background: 'var(--bg-alt)', color: 'var(--fg)', borderRadius: '8px', fontFamily: 'monospace', fontSize: '12px', whiteSpace: 'pre', boxSizing: 'border-box', marginBottom: '8px' } });
    ta.value = text; ta.spellcheck = false;
    root.appendChild(ta);
    root.appendChild(h('div', { style: { display: 'flex', gap: '8px' } }, [
      btn('Сохранить + Reload', async () => {
        await window.api.glazewm.writeConfig(ta.value);
        const rr = await window.api.glazewm.reload();
        toast(rr?.ok ? 'Сохранено + перезагружено' : 'Сохранено (alt+shift+r)', rr?.ok ? 'success' : 'warning');
      }, 'success')
    ]));
  }

  async function drawYasb(root) {
    let raw = await window.api.yasb.readConfig();
    if (!raw) { root.appendChild(h('div', { cls: 'settings-section', text: 'Файл YASB не найден.' })); return; }

    let currentWidgets = parseWidgets(raw);
    let selected = null;

    const previewBox = h('div', { cls: 'settings-section', style: { padding: '12px' } }, [ h('div', { text: 'Превью бара', style: { fontWeight: 700, marginBottom: '8px' } }) ]);
    const preview = h('div', { style: { display: 'flex', alignItems: 'center', gap: '6px', minHeight: '48px', padding: '4px 8px', border: '1px solid var(--border)', borderRadius: '8px', background: 'var(--card)', overflow: 'hidden' } });
    previewBox.appendChild(preview); root.appendChild(previewBox);

    const propsBox = h('div', { cls: 'settings-section', style: { padding: '12px' } }, [ h('div', { text: 'Свойства', style: { fontWeight: 700, marginBottom: '8px' } }) ]);
    const props = h('div'); propsBox.appendChild(props); root.appendChild(propsBox);

    const listBox = h('div', { cls: 'settings-section', style: { padding: '12px' } }, [ h('div', { text: 'Виджеты в баре', style: { fontWeight: 700, marginBottom: '8px' } }) ]);
    const list = h('div', { style: { display: 'flex', flexDirection: 'column', gap: '4px' } }); listBox.appendChild(list); root.appendChild(listBox);

    root.appendChild(h('div', { style: { display: 'flex', gap: '8px', marginTop: '12px' } }, [
      btn('💾 Применить и перезагрузить', async () => {
        const newYaml = replaceWidgetsBlock(raw, currentWidgets);
        const r = await window.api.yasb.writeConfig(newYaml);
        if (!r?.ok) return toast('Ошибка: ' + (r?.error || '?'), 'error');
        toast('Сохранено. YASB перезагрузится.', 'success'); Sound.success();
      }, 'success'),
      btn('Бэкап', async () => {
        const names = await window.api.yasb.backup();
        toast(names?.length ? 'Бэкап: ' + names.join(', ') : 'Нечего', names?.length ? 'success' : 'warning');
      })
    ]));

    function rerender() { drawPreview(); drawProps(); drawList(); }

    function drawPreview() {
      preview.innerHTML = '';
      for (const zone of ['left', 'center', 'right']) {
        const items = currentWidgets[zone] || [];
        const z = h('div', { style: { display: 'flex', gap: '4px', alignItems: 'center', flex: zone === 'center' ? '1' : '0 0 auto', justifyContent: zone === 'center' ? 'center' : zone === 'right' ? 'flex-end' : 'flex-start' } });
        for (const wid of items) {
          const info = W_INFO[wid] || { icon: '▪', name: wid };
          z.appendChild(h('div', {
            text: info.icon + ' ' + info.name,
            style: { padding: '4px 8px', background: selected === wid ? 'var(--accent)' : 'var(--bg-alt)', color: selected === wid ? '#000' : 'var(--fg)', border: '1px solid var(--border)', borderRadius: '4px', fontSize: '11px', cursor: 'pointer', whiteSpace: 'nowrap' },
            on: { click: () => { selected = wid; rerender(); } }
          }));
        }
        if (!items.length) z.appendChild(h('span', { text: '(пусто)', style: { fontSize: '10px', opacity: 0.4 } }));
        preview.appendChild(z);
      }
    }

    function drawProps() {
      props.innerHTML = '';
      if (!selected) { props.appendChild(h('div', { text: 'Кликни виджет', style: { fontSize: '11px', opacity: 0.6, padding: '8px' } })); return; }
      const info = W_INFO[selected] || { icon: '▪', name: selected };
      props.appendChild(h('div', { style: { display: 'flex', gap: '8px', alignItems: 'center', marginBottom: '8px' } }, [
        h('span', { text: info.icon, style: { fontSize: '22px' } }), h('div', { text: info.name, style: { fontWeight: 700 } })
      ]));

      if (selected === 'home') {
        const homeLine = raw.match(/\bhome:[\s\S]*?(?=\n\s{2}\w+:|\n\s{0,1}\w+:|\s*$)/);
        let currentGlyph = '';
        if (homeLine) {
          const lm = homeLine[0].match(/label:\s*["']?<span>(.*?)<\/span>/);
          if (lm) currentGlyph = lm[1];
        }
        props.appendChild(h('div', { text: 'Иконка Home:', style: { fontSize: '11px', fontWeight: 700, marginTop: '8px', marginBottom: '6px' } }));
        const grid = h('div', { style: { display: 'grid', gridTemplateColumns: 'repeat(5, 1fr)', gap: '4px' } });
        for (const d of DISTRO_ICONS) {
          grid.appendChild(h('button', {
            cls: 'btn', html: `<div style="font-size:18px">${d.g}</div><div style="font-size:9px">${d.n}</div>`,
            style: { padding: '6px 2px', display: 'flex', flexDirection: 'column', alignItems: 'center', background: currentGlyph === d.g ? 'var(--accent)' : 'var(--bg-alt)', color: currentGlyph === d.g ? '#000' : 'var(--fg)' },
            on: { click: () => {
              raw = raw.replace(/(\bhome:[\s\S]*?label:\s*)(["']?<span>.*?<\/span>["']?)/, `$1"<span>${d.g}</span>"`);
              toast('Иконка: ' + d.n, 'success'); rerender();
            } }
          }));
        }
        props.appendChild(grid);
      }

      for (const zone of ['left', 'center', 'right']) {
        if (currentWidgets[zone].includes(selected)) {
          props.appendChild(h('button', {
            cls: 'btn danger', text: 'Удалить из ' + zone, style: { marginTop: '10px', width: '100%' },
            on: { click: () => { currentWidgets[zone] = currentWidgets[zone].filter(x => x !== selected); selected = null; toast('Удалён', 'info'); rerender(); } }
          }));
          break;
        }
      }
    }

    function drawList() {
      list.innerHTML = '';
      for (const zone of ['left', 'center', 'right']) {
        list.appendChild(h('div', { text: '— ' + zone + ' —', style: { fontSize: '10px', opacity: 0.6, marginTop: '6px' } }));
        for (const wid of currentWidgets[zone]) {
          const info = W_INFO[wid] || { icon: '▪', name: wid };
          list.appendChild(h('div', { style: { display: 'flex', justifyContent: 'space-between', alignItems: 'center', padding: '4px 8px', background: 'var(--bg-alt)', borderRadius: '4px' } }, [
            h('span', { text: info.icon + ' ' + wid, style: { fontSize: '11px' } }),
            h('div', { style: { display: 'flex', gap: '4px' } }, [
              btn('◀', () => { const i = currentWidgets[zone].indexOf(wid); if (i>0) { [currentWidgets[zone][i-1], currentWidgets[zone][i]] = [currentWidgets[zone][i], currentWidgets[zone][i-1]]; rerender(); } }),
              btn('▶', () => { const i = currentWidgets[zone].indexOf(wid); if (i<currentWidgets[zone].length-1) { [currentWidgets[zone][i+1], currentWidgets[zone][i]] = [currentWidgets[zone][i], currentWidgets[zone][i+1]]; rerender(); } }),
              btn('🗑', () => { currentWidgets[zone] = currentWidgets[zone].filter(x => x !== wid); if (selected === wid) selected = null; rerender(); }, 'danger')
            ])
          ]));
        }
      }
      list.appendChild(h('div', { style: { marginTop: '8px' } }, [
        h('div', { text: 'Добавить виджет:', style: { fontSize: '11px', fontWeight: 700, marginBottom: '4px' } }),
        h('div', { style: { display: 'flex', gap: '4px', flexWrap: 'wrap' } }, ADDABLE.map(wid => {
          const info = W_INFO[wid] || { icon: '▪', name: wid };
          return btn(info.icon + ' ' + info.name, () => {
            const zone = prompt('В какую зону? (left/center/right)', 'right');
            if (!zone || !['left','center','right'].includes(zone)) return;
            if (currentWidgets[zone].includes(wid)) return toast('Уже есть', 'warning');
            currentWidgets[zone].push(wid); rerender();
          });
        }))
      ]));
    }
    rerender();
  }

  function tabStyle() { return { padding: '8px 20px', border: '1px solid var(--border)', borderRadius: '6px', background: 'var(--card)', color: 'var(--fg)', cursor: 'pointer', fontSize: '13px' }; }
  function tabActive() { return { padding: '8px 20px', border: '1px solid var(--accent)', borderRadius: '6px', background: 'var(--accent)', color: '#000', cursor: 'pointer', fontSize: '13px' }; }

  switchTab('yasb');
}
