"""Build both offline roadmap dashboards (Python 3, no dependencies)."""
from pathlib import Path
import re
from html import escape
import json
import base64

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'ROADMAP.md'
OUTPUT = ROOT / 'ROADMAP.html'
EN_SOURCE = ROOT / 'ROADMAP_EN.md'
EN_OUTPUT = ROOT / 'ROADMAP_EN.html'


UI_EN = {
    'Mermaid · исходный код': 'Mermaid · source',
    'Текстовая схема': 'Text diagram',
    'Не выполнено': 'Incomplete',
    'Выполнено': 'Complete',
    'Прогресс ': 'Progress ',
    'Пользователь / GUI': 'User / GUI',
    'Браузер · Markdown': 'Browser · Markdown',
    'Ядро Python': 'Python core',
    'Локальное хранилище': 'Local storage',
    'Проверка команд': 'Command validation',
    'Компоненты · план': 'Components · planned',
    'Чтение и управление': 'Reading and control',
    'Другие интеграции': 'Other integrations',
    'В перспективе': 'Future',
    'Упрощённая схема архитектуры': 'Simplified architecture diagram',
    'Существующее направление': 'Existing integration',
    'Запланировано': 'Planned',
    'Обзорная схема; Plugin Inspector, Piano Roll, Pattern Controller и эксперимент Playlist подробнее показаны в исходной схеме ниже.': 'Overview; see the source diagram below for the Plugin Inspector, Piano Roll, Pattern Controller and experimental Playlist path.',
    '☾ Тёмная': '☾ Dark',
    '☀ Светлая': '☀ Light',
    'После ввода пароля закрытые сведения появятся в соответствующих разделах дорожной карты.': 'Enter the password to show private notes in the relevant roadmap sections. The encrypted notes remain in their original language.',
    'Пароль доступа': 'Access password',
    'Разблокировать': 'Unlock',
    'Перейти к закрытым сведениям': 'Go to private notes',
    'Выйти из Developer Mode': 'Exit Developer Mode',
    'Внутренние сведения о сборках': 'Internal build details',
    'Внутренняя архитектура': 'Internal architecture',
    'Закрытый журнал': 'Private development log',
    'Дополнительная документация': 'Additional documentation',
    'Внутренние детали этапа': 'Internal stage details',
    'Внутренние заметки': 'Internal notes',
    'Закрытый файл ещё не добавлен разработчиком.': 'The developer has not added the private file yet.',
    'Для расшифровки нужен современный браузер и защищённый контекст (HTTPS).': 'Decryption requires a modern browser and a secure context (HTTPS).',
    'Расшифровка…': 'Decrypting…',
    'Закрытые блоки добавлены в основную дорожную карту. При выходе они исчезнут.': 'Private notes (original language) have been added to the roadmap. They disappear when you exit.',
    'Доступ открыт.': 'Access granted.',
    'Неверный пароль, повреждённый файл или ошибка отображения.': 'Incorrect password, damaged file or rendering error.',
    'Завершено': 'Complete',
    'В разработке': 'In progress',
    'Подробная таблица статусов': 'Detailed status table',
    'Проект разработки': 'Development project',
    'Общий прогресс': 'Overall progress',
    'Автономная дорожная карта': 'Offline roadmap',
    'Источник: ROADMAP.md': 'Source: ROADMAP_EN.md',
    'Тема': 'Theme',
    'Активная разработка': 'Active development',
    'План разработки': 'Development roadmap',
    'Основной план': 'Core roadmap',
    'До публичного релиза': 'Toward public release',
    'Проценты отражают количество закрытых этапов, а не объём работы или сроки.': 'Percentages reflect completed stages, not the amount of work or the timeline.',
    'Текущий приоритет': 'Current priority',
    'Подробности и критерии завершения — в соответствующем этапе.': 'See the relevant stage for details and completion criteria.',
    'Поиск по этапам…': 'Search stages…',
    'Поиск по этапам': 'Search stages',
    '>Все<': '>All<',
    '>Готово<': '>Complete<',
    '>В работе<': '>In progress<',
    '>Планы<': '>Planned<',
    '>Развернуть<': '>Expand<',
    '>Свернуть<': '>Collapse<',
    'Нет подходящих этапов.': 'No matching stages.',
    'Статусы только для чтения. Для обновления измените ROADMAP.md и запустите build_roadmap.py.': 'Statuses are read-only. To update, synchronize ROADMAP.md and ROADMAP_EN.md, then run build_roadmap.py.',
}

def localize_ui(text, lang):
    if lang != 'en':
        return text
    # A single pass prevents replacements from accidentally translating their own outputs.
    pattern = '|'.join(re.escape(k) for k in sorted(UI_EN, key=len, reverse=True))
    return re.sub(pattern, lambda m: UI_EN[m[0]], text)

def metadata(s, lang):
    labels = ('Version', 'Updated', 'Current stage', 'Goal') if lang == 'en' else ('Версия', 'Обновлено', 'Текущий этап', 'Цель')
    return tuple(re.search(r'\*\*'+label+r':\*\* ([^·\n]+)' if i < 2 else r'\*\*'+label+r':\*\* (.+)', s)[1].strip() for i,label in enumerate(labels))

def stage_signature(s):
    """Prevent translated pages from silently diverging in stage and task status."""
    parts = re.split(r'^### ([✅🟡⚪]) (\d+) — .+$', s, flags=re.M)
    return [(parts[i], parts[i+1], re.findall(r'^- \[([ xX])\]', parts[i+2], re.M)) for i in range(1,len(parts),3)]


def inline(s):
    s = escape(s)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', s)
    return s

def table_cell(s):
    m = re.fullmatch(r'\*\*(\d+(?:[,.]\d+)?)%\*\*', s)
    if m:
        value = float(m[1].replace(',', '.'))
        if 0 <= value <= 100:
            return f'<div class="table-progress"><progress value="{value}" max="100" aria-label="Прогресс {escape(m[1])}%"></progress><strong>{escape(m[1])}%</strong></div>'
    return inline(s)

def markdown(s):
    out = []; lines = s.splitlines(); i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line == '---': i += 1; continue
        if line.startswith('```'):
            lang = line[3:]; i += 1; chunk = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                chunk.append(lines[i]); i += 1
            out.append('<details class="source"><summary>'+('Mermaid · исходный код' if lang == 'mermaid' else 'Текстовая схема')+'</summary><pre>'+escape('\n'.join(chunk))+'</pre></details>'); i += 1; continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]; i += 1
                if all(re.fullmatch(r'[:\- ]+', c) for c in cells): continue
                rows.append(cells)
            if rows:
                out.append('<div class="tablewrap"><table><thead><tr>'+''.join('<th>'+inline(c)+'</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+table_cell(c)+'</td>' for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>')
            continue
        m = re.match(r'^(#{1,6}) (.*)', line)
        if m:
            level = min(6, max(3,len(m[1]))); out.append(f'<h{level}>{inline(m[2])}</h{level}>'); i+=1; continue
        m = re.match(r'^- \[([ xX])\] (.*)', line)
        if m:
            done = m[1].lower()=='x'
            out.append(f'<div class="task {"done" if done else ""}"><span class="tick" aria-label="{"Выполнено" if done else "Не выполнено"}">{"✓" if done else ""}</span><span>{inline(m[2])}</span></div>'); i+=1; continue
        if line.startswith('- ') or re.match(r'^\d+\. ',line):
            ordered = not line.startswith('- '); tag='ol' if ordered else 'ul'; items=[]
            while i < len(lines):
                item=lines[i].strip(); match=re.match(r'^\d+\. (.*)' if ordered else r'^- (.*)', item)
                if not match or item.startswith('- ['): break
                items.append('<li>'+inline(match[1])+'</li>'); i+=1
            out.append('<'+tag+'>'+''.join(items)+'</'+tag+'>'); continue
        out.append('<p>'+inline(line.lstrip('> '))+'</p>'); i+=1
    return '\n'.join(out)

def count_tasks(s):
    marks=re.findall(r'^- \[([ xX])\]',s,re.M)
    return sum(m.lower()=='x' for m in marks),len(marks)

CSS = r'''
:root{color-scheme:dark;--bg:#101217;--panel:#191c23;--panel2:#20242d;--line:#303640;--fg:#e9ecf2;--muted:#a0a9ba;--green:#57c99b;--amber:#eab45f;--blue:#8eb6f5;--shadow:0 12px 40px #0002}body.light{color-scheme:light;--bg:#f4f6fa;--panel:#fff;--panel2:#eff2f7;--line:#dce1ea;--fg:#222b3a;--muted:#566477;--green:#087952;--amber:#975d08;--blue:#315eaa;--shadow:0 12px 40px #3545680a}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.65 'Segoe UI',system-ui,sans-serif}a{color:var(--blue)}.layout{max-width:1320px;margin:auto;display:grid;grid-template-columns:245px minmax(0,1fr);gap:38px;padding:32px 32px 70px}aside{position:sticky;top:24px;align-self:start;max-height:calc(100vh - 48px);overflow:auto}.brand{font-weight:750;font-size:19px;letter-spacing:-.4px}.eyebrow{font-size:11px;letter-spacing:1.6px;text-transform:uppercase;color:var(--muted);font-weight:700}.nav{display:flex;flex-direction:column;gap:4px;margin:26px 0}.nav a{text-decoration:none;color:var(--muted);padding:8px 11px;border-radius:8px;font-size:13px}.nav a:hover{background:var(--panel2);color:var(--fg)}.aside-note{border-top:1px solid var(--line);padding-top:16px;font-size:12px;color:var(--muted)}main{min-width:0}header{margin-bottom:26px}h1{font-size:clamp(34px,5vw,55px);letter-spacing:-2px;line-height:1.1;margin:8px 0 12px}header p{max-width:750px;color:var(--muted);margin:0}h2{font-size:23px;letter-spacing:-.5px;margin:32px 0 15px;scroll-margin-top:20px}h3,h4{margin:22px 0 8px;line-height:1.4}p{margin:10px 0}strong{font-weight:680}.panel,.stage{background:var(--panel);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow)}.panel{padding:22px;margin-bottom:16px}.dashboard{display:grid;grid-template-columns:1fr 1fr;gap:12px}.dashboard .panel{margin:0}.big{font-size:42px;font-weight:750;line-height:1.1;letter-spacing:-1.6px;font-variant-numeric:tabular-nums;margin:10px 0}.green{color:var(--green)}.amber{color:var(--amber)}.muted{color:var(--muted)}.bar{height:8px;background:var(--panel2);border-radius:99px;overflow:hidden;margin:13px 0 8px}.bar i{display:block;height:100%;border-radius:99px;background:var(--green)}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:12px}.stat{padding:15px 20px;background:var(--panel);border:1px solid var(--line);border-radius:12px}.stat b{font-size:27px;display:block;line-height:1.2}.stat span{font-size:12px;color:var(--muted)}.note{font-size:12px;color:var(--muted);margin:12px 0 20px}.current{display:flex;align-items:center;gap:15px;margin-top:18px}.current .statusicon{flex-shrink:0}.current strong{display:block;font-size:18px}.current .muted{font-size:13px}.toolbar{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 6px;align-items:center}.toolbar input{flex:1;min-width:165px}button,input{font:inherit;color:var(--fg);border:1px solid var(--line);border-radius:9px;padding:8px 12px;background:var(--panel);font-size:13px}button{cursor:pointer}button:hover,button[aria-pressed=true]{border-color:var(--blue);color:var(--blue)}button:focus-visible,input:focus-visible,summary:focus-visible{outline:2px solid var(--blue);outline-offset:3px}.stage{margin:10px 0;overflow:hidden;scroll-margin-top:20px}.stage summary{list-style:none;display:flex;align-items:center;gap:12px;padding:17px 19px;cursor:pointer}.stage summary::-webkit-details-marker{display:none}.stage summary:after{content:'›';font-size:23px;color:var(--muted);line-height:1;margin-left:4px;transition:transform .15s}.stage[open] summary:after{transform:rotate(90deg)}.statusicon{width:34px;height:34px;border:1px solid var(--line);border-radius:10px;display:grid;place-items:center;font-size:20px}.complete .statusicon{color:var(--green);background:color-mix(in srgb,var(--green) 10%,transparent)}.active .statusicon,.current .statusicon{color:var(--amber);background:color-mix(in srgb,var(--amber) 10%,transparent)}.planned .statusicon{color:var(--muted)}.stage-title{flex:1;min-width:0;font-size:16px;font-weight:650}.stage-title small{display:block;color:var(--muted);font-size:11px;font-weight:400}.stage-status{font-size:12px;color:var(--muted);white-space:nowrap}.complete .stage-status{color:var(--green)}.active .stage-status{color:var(--amber)}.body{border-top:1px solid var(--line);padding:16px 21px 22px}.task{display:flex;gap:11px;align-items:baseline;margin:8px 0}.tick{width:17px;height:17px;flex-shrink:0;border:1px solid var(--muted);border-radius:5px;display:inline-grid;place-items:center;font-size:13px;line-height:1;position:relative;top:2px}.done .tick{background:color-mix(in srgb,var(--green) 15%,transparent);border-color:var(--green);color:var(--green)}.task.done>span:last-child{color:var(--muted)}code,pre{font:12px/1.6 Consolas,monospace;background:var(--panel2);border-radius:5px}code{padding:2px 5px;overflow-wrap:anywhere}pre{padding:14px;overflow:auto;white-space:pre}.source{margin:12px 0;color:var(--muted)}.source summary{cursor:pointer}.tablewrap{overflow:auto}table{width:100%;border-collapse:collapse;font-size:13px}th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}th{color:var(--muted);font-size:12px}tr:last-child td{border-bottom:0}ul,ol{padding-left:22px}.arch{display:block;width:100%;max-width:760px;margin:12px auto}.arch rect{fill:var(--panel2);stroke:var(--line);stroke-width:1.2}.arch .good{stroke:var(--green)}.arch .future{stroke:var(--amber);stroke-dasharray:5 4}.arch text{fill:var(--fg);font:13px 'Segoe UI',sans-serif;text-anchor:middle}.arch .sub{fill:var(--muted);font-size:10px}.arch path{stroke:var(--muted);fill:none;stroke-width:1.5}.arch .dash{stroke:var(--amber);stroke-dasharray:5 5}.legend{display:flex;flex-wrap:wrap;gap:16px;font-size:12px;color:var(--muted)}footer{color:var(--muted);font-size:12px;margin-top:40px}#empty{display:none;color:var(--muted);padding:10px} [hidden]{display:none!important}@media(max-width:850px){.layout{grid-template-columns:1fr;gap:16px;padding:18px}aside{position:static;max-height:none}.nav{flex-direction:row;overflow:auto;white-space:nowrap;margin:10px 0}.aside-note{display:none}}@media(max-width:500px){.dashboard{grid-template-columns:1fr}.stat{padding:12px}.stage summary{padding:13px 12px}.stage-status{display:none}.body{padding:13px}.panel{padding:16px}.big{font-size:34px}}
'''

CSS += "\n/* Smooth table progress and private panel */\n.table-progress{display:flex;align-items:center;gap:12px;min-width:145px}.table-progress progress{appearance:none;-webkit-appearance:none;width:clamp(80px,15vw,180px);height:8px;border:0;border-radius:99px;background:var(--panel2);overflow:hidden}.table-progress progress::-webkit-progress-bar{background:var(--panel2);border-radius:99px}.table-progress progress::-webkit-progress-value{background:var(--green);border-radius:99px}.table-progress progress::-moz-progress-bar{background:var(--green);border-radius:99px}.table-progress strong{white-space:nowrap;font-variant-numeric:tabular-nums}\n.dev-heading{display:flex;align-items:center;gap:12px}.dev-heading h2{margin:0;flex:1}.dev-form{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.dev-form input{flex:1;min-width:150px}.dev-lock{font-size:12px;color:var(--muted)}#dev-plaintext{white-space:pre-wrap;overflow-wrap:anywhere;max-height:65vh;overflow:auto}#dev-message{min-height:1.6em}\n"

CSS += """
.lang-switch{display:flex;gap:4px;align-items:center;width:max-content;margin:12px 0 0;padding:3px;border:1px solid var(--line);border-radius:9px;background:var(--panel)}
.lang-switch a{min-width:42px;padding:3px 8px;text-align:center;border-radius:6px;color:var(--muted);font-size:12px;font-weight:700;text-decoration:none}
.lang-switch a[aria-current=page]{background:var(--panel2);color:var(--fg)}
.lang-switch a:hover,.lang-switch a:focus-visible{color:var(--blue);outline:1px solid var(--blue)}
"""
# An explanatory visual for the current known architecture; the Mermaid source remains below.
def diagram():
    nodes=[(245,10,230,54,'Пользователь / GUI','Браузер · Markdown','good'),(245,90,230,58,'Ядро Python','Ollama · GPT-OSS:20b','good'),(14,195,160,52,'Web Search','DDGS / Web Reader','good'),(192,195,155,52,'Memory','Локальное хранилище','good'),(365,195,170,52,'MCP Adapter','Проверка команд','good'),(552,195,154,52,'Generative UI','Компоненты · план','future'),(365,293,170,52,'MCP Worker','FL Studio MCP','good'),(14,293,230,52,'Project Reader / MIDI','FL Bridge','good'),(278,390,220,56,'FL Studio','Чтение и управление','good'),(552,293,154,52,'Другие интеграции','В перспективе','future')]
    lines=['M360 64V90','M360 148V170H94V195','M360 170H270V195','M360 170H450V195','M450 247V293','M450 345V365H388V390','M360 170H129V293','M129 345V365H388V390']
    future=['M360 170H629V195','M629 247V265H450V247','M629 247V293']
    return '<svg class="arch" viewBox="0 0 720 460" role="img" aria-label="Упрощённая схема архитектуры">'+''.join(f'<path d="{d}"/>' for d in lines)+''.join(f'<path class="dash" d="{d}"/>' for d in future)+''.join(f'<rect class="{c}" x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/><text x="{x+w/2}" y="{y+22}">{escape(t)}</text><text class="sub" x="{x+w/2}" y="{y+39}">{escape(sub)}</text>' for x,y,w,h,t,sub,c in nodes)+'</svg><div class="legend"><span class="green">● Существующее направление</span><span class="amber">┄ Запланировано</span></div><p class="note">Обзорная схема; Plugin Inspector, Piano Roll, Pattern Controller и эксперимент Playlist подробнее показаны в исходной схеме ниже.</p>'

JS = r'''
const stages=[...document.querySelectorAll('.stage')];
let filter='all';const search=document.querySelector('#search');
function refresh(){const q=search.value.trim().toLowerCase();for(const s of stages){const show=(filter==='all'||s.dataset.status===filter)&&s.textContent.toLowerCase().includes(q);s.hidden=!show;if(show&&q)s.open=true;}document.querySelector('#empty').style.display=stages.every(s=>s.hidden)?'block':'none';for(const g of document.querySelectorAll('.group'))g.hidden=[...g.querySelectorAll('.stage')].every(s=>s.hidden);}
search.addEventListener('input',refresh);for(const b of document.querySelectorAll('[data-filter]'))b.addEventListener('click',()=>{filter=b.dataset.filter;for(const x of document.querySelectorAll('[data-filter]'))x.setAttribute('aria-pressed',String(x===b));refresh();});
document.querySelector('#expand').onclick=()=>stages.filter(s=>!s.hidden).forEach(s=>s.open=true);document.querySelector('#collapse').onclick=()=>stages.forEach(s=>s.open=false);
const theme=document.querySelector('#theme');function setTheme(light){document.body.classList.toggle('light',light);theme.textContent=light?'☾ Тёмная':'☀ Светлая';try{localStorage.setItem('roadmap-theme',light?'light':'dark')}catch{}}
try{setTheme(localStorage.getItem('roadmap-theme')==='light')}catch{setTheme(false)}theme.onclick=()=>setTheme(!document.body.classList.contains('light'));
'''

CSS += "\n/* Private documentation appears in context only after successful decryption. */\n.mode-line{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 12px}.mode-chip{font-size:11px;font-weight:700;letter-spacing:.7px;border:1px solid var(--line);border-radius:999px;padding:3px 10px;color:var(--muted)}body.dev-mode .mode-chip{color:var(--green);border-color:var(--green);background:color-mix(in srgb,var(--green) 8%,transparent)}.private-card{margin:18px 0 2px;padding:17px;border:1px solid var(--line);border-left:3px solid var(--green);border-radius:12px;background:var(--panel2);overflow-wrap:anywhere}.private-card .eyebrow{color:var(--green);margin-bottom:8px}.private-card h3{margin:8px 0 12px;font-size:17px}.private-card h4{font-size:14px}.private-card table{background:var(--panel);border-radius:8px}.private-card .task.done>span:last-child{color:var(--fg)}.private-card pre{white-space:pre-wrap;overflow-wrap:anywhere}.private-marker{color:var(--green);font-size:11px;white-space:nowrap}body.dev-mode #dev-state{color:var(--green)}#dev-nav{font-weight:650}body.dev-mode #dev-nav{color:var(--green)}\n"
DEV_PANEL = "<section id=\"developer-access\"><div class=\"panel\"><div class=\"dev-heading\"><span class=\"statusicon\" aria-hidden=\"true\" id=\"dev-icon\">🔒</span><h2>Developer Access</h2><span id=\"dev-state\" class=\"dev-lock\">Locked</span></div><p class=\"muted\" id=\"dev-description\">После ввода пароля закрытые сведения появятся в соответствующих разделах дорожной карты.</p><form class=\"dev-form\" id=\"dev-form\"><input type=\"password\" id=\"dev-password\" placeholder=\"Пароль доступа\" aria-label=\"Пароль доступа\" autocomplete=\"off\" required><button type=\"submit\" id=\"dev-unlock\">Разблокировать</button></form><p id=\"dev-message\" class=\"muted\" role=\"status\"></p><div id=\"dev-content\" hidden><button type=\"button\" id=\"dev-jump\">Перейти к закрытым сведениям</button> <button type=\"button\" id=\"dev-lock\">Выйти из Developer Mode</button></div></div></section>"
JS += "\nconst devForm=document.querySelector('#dev-form'),devPassword=document.querySelector('#dev-password'),devMessage=document.querySelector('#dev-message'),devContent=document.querySelector('#dev-content'),devState=document.querySelector('#dev-state'),devUnlock=document.querySelector('#dev-unlock');\nconst devPayload=document.querySelector('#dev-payload').textContent.trim();\nconst devMode=document.querySelector('#dev-mode-chip'),devTopLock=document.querySelector('#dev-top-lock'),devNav=document.querySelector('#dev-nav'),devIcon=document.querySelector('#dev-icon'),devDescription=document.querySelector('#dev-description');\nlet devEpoch=0,devFirst=null;\nfunction decode64(s){return Uint8Array.from(atob(s),c=>c.charCodeAt(0))}\nfunction el(tag,cls='',value=''){const node=document.createElement(tag);if(cls)node.className=cls;if(value)node.textContent=value;return node;}\nfunction appendInline(node,s){\n  // The decrypted document is data, never executable HTML.\n  for(const part of s.split(/(\\x60[^\\x60]+\\x60|\\*\\*[^*]+\\*\\*)/g)){\n    if(part.startsWith('\\x60')&&part.endsWith('\\x60')&&part.length>1)node.append(el('code','',part.slice(1,-1)));\n    else if(part.startsWith('**')&&part.endsWith('**')&&part.length>3)node.append(el('strong','',part.slice(2,-2)));\n    else node.append(document.createTextNode(part));\n  }\n}\nfunction norm(s){return s.replace(/[\\x60*]/g,'').trim().toLowerCase();}\nfunction splitPrivate(text){\n  const blocks=new Map();let target='environment',extras=false;\n  function add(where,line){if(!blocks.has(where))blocks.set(where,[]);blocks.get(where).push(line);}\n  for(const line of text.replace(/\\r\\n?/g,'\\n').split('\\n')){\n    const t=line.trim();\n    if(/^#{1,2}\\s+/.test(t)){\n      const h=t.replace(/^#+\\s+/,'');\n      const stage=h.match(/^(?:этап|stage)\\s+(\\d{1,2})\\b/i);\n      if(stage){target='stage-'+Number(stage[1]);extras=false;continue;}\n      if(/архитектур/i.test(h)){target='architecture';extras=false;continue;}\n      if(/рабочее окружение|сборки|структура проекта|исходники/i.test(h)){target='environment';extras=false;continue;}\n      if(/журнал/i.test(h)){target='journal';extras=false;continue;}\n      target='additional';extras=false;add(target,line);continue;\n    }\n    if(/^дополнительные внутренние ссылки\\s*:/i.test(t)){extras=true;continue;}\n    if(extras&&t){\n      if(/сохранять информацию|локальное хранилище/i.test(t)){add('stage-6',line);continue;}\n      if(/подготовить архив|установочн.*архив/i.test(t)){add('stage-10',line);continue;}\n      if(/создать модуль|предлагаемая архитектура/i.test(t)){add('stage-12',line);continue;}\n      add('additional',line);continue;\n    }\n    add(target,line);\n  }\n  return blocks;\n}\nfunction renderPrivateMarkdown(lines,host,publicKeys){\n  let i=0;\n  while(i<lines.length){\n    const t=lines[i].trim();if(!t||t==='---'){i++;continue;}\n    if(t.startsWith('\\x60\\x60\\x60')){\n      const code=[];i++;\n      while(i<lines.length&&!lines[i].trim().startsWith('\\x60\\x60\\x60'))code.push(lines[i++]);\n      if(i<lines.length)i++;host.append(el('pre','',code.join('\\n')));continue;\n    }\n    if(t.startsWith('|')){\n      const rows=[];\n      while(i<lines.length&&lines[i].trim().startsWith('|')){\n        const cells=lines[i++].trim().replace(/^\\||\\|$/g,'').split('|').map(s=>s.trim());\n        if(cells.every(c=>/^:?-{2,}:?$/.test(c)))continue;\n        rows.push(cells);\n      }\n      if(!rows.length)continue;\n      const isEnvironment=norm(rows[0][0])==='компонент'&&norm(rows[0][1]||'')==='состояние';\n      const body=rows.slice(1).filter(row=>!isEnvironment||!publicKeys.has(JSON.stringify(row.map(norm))));\n      if(!body.length)continue;\n      const wrap=el('div','tablewrap'),table=el('table'),head=el('thead'),tbody=el('tbody');\n      function rowTo(parent,tag,row){const tr=el('tr');for(const cell of row){const td=el(tag);appendInline(td,cell);tr.append(td);}parent.append(tr);}\n      rowTo(head,'th',rows[0]);for(const row of body)rowTo(tbody,'td',row);\n      table.append(head,tbody);wrap.append(table);host.append(wrap);continue;\n    }\n    const task=t.match(/^-\\s*\\[([xX ])\\]\\s+(.*)$/);\n    if(task){const done=task[1].toLowerCase()==='x',div=el('div','task'+(done?' done':'')),tick=el('span','tick',done?'✓':'');tick.setAttribute('aria-label',done?'Выполнено':'Не выполнено');const span=el('span');appendInline(span,task[2]);div.append(tick,span);host.append(div);i++;continue;}\n    const h=t.match(/^#{1,6}\\s+(.*)$/);if(h){const heading=el('h4');appendInline(heading,h[1]);host.append(heading);i++;continue;}\n    if(/^[-*]\\s+/.test(t)||/^\\d+\\.\\s+/.test(t)){\n      const ordered=/^\\d+\\./.test(t),rx=ordered?/^\\d+\\.\\s+(.*)$/:/^[-*]\\s+(.*)$/;\n      const list=el(ordered?'ol':'ul');while(i<lines.length){const match=lines[i].trim().match(rx);if(!match||/^\\[[xX ]\\]/.test(match[1]))break;const li=el('li');appendInline(li,match[1]);list.append(li);i++;}if(list.childNodes.length){host.append(list);continue;}\n    }\n    const p=el('p');appendInline(p,t.replace(/^>\\s*/,''));host.append(p);i++;\n  }\n}\nfunction sectionMatching(rx){return [...document.querySelectorAll('main>section')].find(s=>rx.test(s.querySelector('h2')?.textContent||''));}\nfunction insertPrivate(text){\n  const blocks=splitPrivate(text);\n  const environment=sectionMatching(/рабочее окружение|development environment/i),architecture=sectionMatching(/архитектура|architecture/i),journal=sectionMatching(/журнал разработки|development log/i);\n  const titles={environment:'Внутренние сведения о сборках',architecture:'Внутренняя архитектура',journal:'Закрытый журнал',additional:'Дополнительная документация'};\n  const entries=[...blocks].sort(([a],[b])=>a==='environment'?-1:b==='environment'?1:0);\n  for(const [key,lines] of entries){\n    if(!lines.some(s=>s.trim()))continue;\n    const stage=/^stage-\\d+$/.test(key)?document.getElementById(key):null;\n    const section=key==='environment'?environment:key==='architecture'?architecture:key==='journal'?journal:null;\n    const host=stage?.querySelector('.body')||section?.querySelector('.panel');\n    const card=el('div','private-card');card.dataset.privateRendered='true';\n    card.append(el('div','eyebrow','🔒 Developer only'),el('h3','',stage?'Внутренние детали этапа':titles[key]||'Внутренние заметки'));\n    const body=el('div');const keys=new Set(host?[...host.querySelectorAll('tbody tr')].map(tr=>JSON.stringify([...tr.cells].map(td=>norm(td.textContent)))):[]);\n    renderPrivateMarkdown(lines,body,keys);\n    if(!body.childNodes.length)continue;\n    card.append(body);\n    if(host){host.append(card);if(stage){const mark=el('span','private-marker','🔒 Private');mark.dataset.privateRendered='true';stage.querySelector('summary').append(mark);}}\n    else{const extra=el('section');extra.dataset.privateRendered='true';extra.append(card);const before=journal||document.querySelector('#developer-access');before.before(extra);}\n    if(!devFirst)devFirst=card;\n  }\n}\nfunction jumpPrivate(){\n  if(!devFirst)return;\n  // A stage may be hidden by filters or collapsed.\n  const stage=devFirst.closest('.stage');\n  if(stage){search.value='';filter='all';for(const b of document.querySelectorAll('[data-filter]'))b.setAttribute('aria-pressed',String(b.dataset.filter==='all'));refresh();stage.open=true;}\n  devFirst.scrollIntoView({block:'start',behavior:'smooth'});\n}\nfunction lockDev(){\n  devEpoch++;\n  if(document.body.classList.contains('dev-mode'))search.value='';\n  for(const n of document.querySelectorAll('[data-private-rendered]'))n.remove();\n  devFirst=null;devPassword.value='';devContent.hidden=true;devForm.hidden=false;devState.textContent='Locked';devMode.textContent='Public';devTopLock.hidden=true;devNav.textContent='🔒 Developer Access';devIcon.textContent='🔒';document.body.classList.remove('dev-mode');\n  devDescription.textContent='После ввода пароля закрытые сведения появятся в соответствующих разделах дорожной карты.';\n  devMessage.textContent='';refresh();\n}\nif(!devPayload){devPassword.disabled=true;devUnlock.disabled=true;devMessage.textContent='Закрытый файл ещё не добавлен разработчиком.';}\nelse if(!globalThis.crypto?.subtle){devPassword.disabled=true;devUnlock.disabled=true;devMessage.textContent='Для расшифровки нужен современный браузер и защищённый контекст (HTTPS).';}\ndevForm.addEventListener('submit',async e=>{\n  e.preventDefault();if(!devPayload||devUnlock.disabled)return;\n  const epoch=++devEpoch;let pass=devPassword.value;let clear=null;devPassword.value='';devUnlock.disabled=true;devMessage.textContent='Расшифровка…';\n  try{\n    const p=JSON.parse(new TextDecoder().decode(decode64(devPayload)));\n    if(p.version!==1||p.kdf!=='PBKDF2-SHA256'||p.iterations!==600000||p.cipher!=='AES-256-GCM')throw Error('format');\n    const salt=decode64(p.salt),iv=decode64(p.iv),data=decode64(p.data);if(salt.length!==16||iv.length!==12||data.length<16)throw Error('format');\n    const material=await crypto.subtle.importKey('raw',new TextEncoder().encode(pass),'PBKDF2',false,['deriveKey']);pass='';\n    const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt,iterations:600000,hash:'SHA-256'},material,{name:'AES-GCM',length:256},false,['decrypt']);\n    clear=await crypto.subtle.decrypt({name:'AES-GCM',iv,tagLength:128},key,data);\n    if(epoch!==devEpoch)return;\n    insertPrivate(new TextDecoder('utf-8',{fatal:true}).decode(clear));\n    devContent.hidden=false;devForm.hidden=true;devState.textContent='Unlocked';devMode.textContent='Developer Mode';devTopLock.hidden=false;devNav.textContent='🔓 Developer Mode';devIcon.textContent='🔓';document.body.classList.add('dev-mode');\n    devDescription.textContent='Закрытые блоки добавлены в основную дорожную карту. При выходе они исчезнут.';\n    devMessage.textContent='Доступ открыт.';refresh();jumpPrivate();\n  }catch{if(epoch===devEpoch){lockDev();devMessage.textContent='Неверный пароль, повреждённый файл или ошибка отображения.';}}\n  finally{if(clear)new Uint8Array(clear).fill(0);pass='';devUnlock.disabled=false;}\n});\ndocument.querySelector('#dev-lock').addEventListener('click',lockDev);\ndocument.querySelector('#dev-top-lock').addEventListener('click',lockDev);\ndocument.querySelector('#dev-jump').addEventListener('click',jumpPrivate);\nwindow.addEventListener('pagehide',lockDev);\nfor(const link of document.querySelectorAll('.lang-switch a'))link.addEventListener('click',()=>{if(location.hash)link.href=link.href.split('#')[0]+location.hash;});\n"

def build(lang, source, output):
    private_file = ROOT / 'private.enc'
    private_payload = base64.b64encode(private_file.read_bytes()).decode('ascii') if private_file.is_file() else ''
    s=source.read_text(encoding='utf-8'); version,date,current,goal=metadata(s,lang)
    sections=list(re.finditer(r'^## (.+)$',s,re.M)); stages=[]; group_html=[]; extras=[]; nav=[]
    for i,sec in enumerate(sections):
        title=sec[1]; chunk=s[sec.end():sections[i+1].start() if i+1<len(sections) else len(s)]
        if re.match(r'^(I|II|III|IV)\. ',title):
            groupid=f'g{i}'; nav.append((groupid,title)); parts=[]; matches=list(re.finditer(r'^### ([✅🟡⚪]) (\d+) — (.+)$',chunk,re.M))
            for j,m in enumerate(matches):
                state={'✅':'complete','🟡':'active','⚪':'planned'}[m[1]]; n=int(m[2]); name=m[3]; body=chunk[m.end():matches[j+1].start() if j+1<len(matches) else len(chunk)]; done,total=count_tasks(body); stages.append((n,state)); label={'complete':'Завершено','active':'В разработке','planned':'Запланировано'}[state]; icon={'complete':'✓','active':'◔','planned':'○'}[state]; opened=' open' if state=='active' else ''
                task_count=f'{done} / {total} tasks checked' if lang=='en' else f'{done} / {total} пунктов отмечено'
                parts.append(f'<details id="stage-{n}" class="stage {state}" data-status="{state}"{opened}><summary><span class="statusicon">{icon}</span><span class="stage-title">{n:02d} — {escape(name)}<small>{task_count}</small></span><span class="stage-status">{label}</span></summary><div class="body">{markdown(body)}</div></details>')
            group_html.append(f'<section class="group" id="{groupid}"><h2>{escape(title)}</h2>'+''.join(parts)+'</section>')
        elif title.startswith('📊'):
            extras.append(('overview-detail','Подробная таблица статусов',chunk))
        else:
            extras.append((f'e{i}',title,chunk))
    n=len(stages); done=sum(st=='complete' for _,st in stages); main_total=sum(k<=13 for k,_ in stages); main_done=sum(k<=13 and st=='complete' for k,st in stages); active=sum(st=='active' for _,st in stages)
    def progress(label,a,b):
        v=100*a/b; fmt=f'{v:.2f}'.rstrip('0').rstrip('.'); fmt=fmt if lang=='en' else fmt.replace('.',','); count=f'{a} of {b} stages completed' if lang=='en' else f'{a} из {b} этапов завершены'; return f'<div class="panel"><div class="muted">{label}</div><div class="big green">{fmt}%</div><div class="bar" role="progressbar" aria-label="{label}" aria-valuenow="{v:.2f}" aria-valuemin="0" aria-valuemax="100"><i style="width:{v}%"></i></div><div class="muted">{count}</div></div>'
    extra_html=[]
    for ident,title,chunk in extras:
        nav.append((ident,title)); extra_html.append(f'<section id="{ident}"><h2>{escape(title)}</h2><div class="panel">'+(diagram() if ('Архитектура' in title or 'Architecture' in title) else '')+markdown(chunk)+'</div></section>')
    nav_html=''.join(f'<a href="#{ident}">{escape(t)}</a>' for ident,t in nav)
    lang_nav=('<nav class="lang-switch" aria-label="Language / Язык"><a href="ROADMAP.html" lang="ru" hreflang="ru" '+('aria-current="page"' if lang=='ru' else '')+'>RU</a><a href="ROADMAP_EN.html" lang="en" hreflang="en" '+('aria-current="page"' if lang=='en' else '')+'>EN</a></nav>')
    html=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Local AI · Roadmap {escape(version)}</title><style>{CSS}</style></head><body><div class="layout"><aside><div class="eyebrow">Проект разработки</div><div class="brand">Local AI / Roadmap</div><div class="muted">v{escape(version)} · {escape(date)}</div>{lang_nav}<nav class="nav"><a href="#top">Общий прогресс</a>{nav_html}<a id="dev-nav" href="#developer-access">🔒 Developer Access</a></nav><div class="aside-note">Автономная дорожная карта<br>Источник: ROADMAP.md<br><button id="theme" style="margin-top:12px">☀ Светлая</button></div><button id="theme-mobile" hidden>Тема</button></aside><main id="top"><header><div class="mode-line"><span id="dev-mode-chip" class="mode-chip">Public</span><button type="button" id="dev-top-lock" hidden>🔒 Выйти из Developer Mode</button></div><div class="eyebrow">Активная разработка · v{escape(version)}</div><h1>План разработки</h1><p>{escape(goal)}</p></header><div class="dashboard">{progress('Основной план',main_done,main_total)}{progress('До публичного релиза',done,n)}</div><div class="stats"><div class="stat"><b class="green">{done}</b><span>Завершено</span></div><div class="stat"><b class="amber">{active}</b><span>В разработке</span></div><div class="stat"><b>{n-done-active}</b><span>Запланировано</span></div></div><p class="note">Проценты отражают количество закрытых этапов, а не объём работы или сроки.</p><div class="panel current"><span class="statusicon">◔</span><div><div class="eyebrow">Текущий приоритет</div><strong>{escape(current)}</strong><span class="muted">Подробности и критерии завершения — в соответствующем этапе.</span></div></div><div class="toolbar"><input id="search" type="search" placeholder="Поиск по этапам…" aria-label="Поиск по этапам"><button data-filter="all" aria-pressed="true">Все</button><button data-filter="complete" aria-pressed="false">Готово</button><button data-filter="active" aria-pressed="false">В работе</button><button data-filter="planned" aria-pressed="false">Планы</button><button id="expand">Развернуть</button><button id="collapse">Свернуть</button></div><p id="empty">Нет подходящих этапов.</p>{''.join(group_html)}{''.join(extra_html)}{DEV_PANEL}<script id="dev-payload" type="application/octet-stream">{private_payload}</script><footer>Local AI Assistant · Roadmap v{escape(version)} · {escape(date)}<br>Статусы только для чтения. Для обновления измените ROADMAP.md и запустите build_roadmap.py.</footer></main></div><script>{JS}</script></body></html>'''
    # Keep theme available on narrow screens too.
    html=html.replace('.aside-note{display:none}', '.aside-note{display:block;margin:8px 0;padding:0;border:0}.aside-note br{display:none}.aside-note #theme{margin-left:10px}')
    html=localize_ui(html,lang).replace('Language / Язык','Language' if lang=='en' else 'Язык')
    if lang=='ru':
        html=html.replace('Для обновления измените ROADMAP.md и запустите build_roadmap.py.', 'Для обновления синхронизируйте ROADMAP.md и ROADMAP_EN.md и запустите build_roadmap.py.')
    output.write_text(html,encoding='utf-8'); print(f'Created {output.name}: {n} stages, {done} complete, {active} active.')

if __name__=='__main__':
    ru=SOURCE.read_text(encoding='utf-8')
    en=EN_SOURCE.read_text(encoding='utf-8')
    if metadata(ru,'ru')[:2] != metadata(en,'en')[:2] or stage_signature(ru) != stage_signature(en):
        raise SystemExit('ROADMAP.md and ROADMAP_EN.md are out of sync (version, date or stage/task status).')
    build('ru', SOURCE, OUTPUT)
    build('en', EN_SOURCE, EN_OUTPUT)
