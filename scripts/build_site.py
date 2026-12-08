# -*- coding: utf-8 -*-
"""把 JSON 数据嵌入到两个纯静态页面，避免 file:// 下的 CORS 问题。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

elements = json.loads((DATA / "elements.json").read_text(encoding="utf-8"))
relations = json.loads((DATA / "relations.json").read_text(encoding="utf-8"))
sources = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))
summary = json.loads((DATA / "summary.json").read_text(encoding="utf-8"))
CSS_TEXT = (ASSETS / "style.css").read_text(encoding="utf-8")


def js(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


DATA_JS = (
    "const ELEMENTS = " + js(elements) + ";\n"
    "const RELATIONS = " + js(relations) + ";\n"
    "const SOURCES = " + js(sources) + ";\n"
    "const SUMMARY = " + js(summary) + ";\n"
)

HEAD = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>设计史论知识库 · Swiss Style</title>
<style>
""" + CSS_TEXT + """
</style>
</head>
<body>
"""

MAST = """<header class="masthead"><div class="wrap"><div class="mastgrid">
<div class="brand">
  <div class="kicker">Design History / Knowledge System</div>
  <h1>设计史论知识库</h1>
</div>
<div class="meta">
  <div>SWISS STYLE · INTERNATIONAL TYPOGRAPHIC STYLE</div>
  <div>2026-12-08 · WorkBuddy / GitHub</div>
  <div class="navlinks"><a href="index.html">索引</a><a href="mindmap.html">动态图谱</a><a href="workbench.html" class="nav-cta">知识元工作台 →</a></div>
</div>
</div></div></header>
"""

index_body = HEAD + MAST + f"""<div class="wrap">
<div class="stats">
  <div class="stat"><b>{summary['sources']}</b><span>来源 / Sources</span></div>
  <div class="stat"><b>{summary['elements']}</b><span>知识元 / Elements</span></div>
  <div class="stat"><b>{summary['relations']}</b><span>关系 / Relations</span></div>
  <div class="stat"><b>{len(summary['relations_by_type'])}</b><span>关系类型 / Types</span></div>
</div>

<section class="section">
  <div class="section-head"><div class="num">01</div><div class="title"><h2>知识元索引</h2></div>
  <div class="desc">粒度：可独立著录、可回溯来源的史论实体或命题；支持即时筛选。</div></div>
  <div class="toolbar">
    <input id="q" type="search" placeholder="检索知识元 / 定义 / 来源 ID">
    <select id="type"><option value="">全部类型</option></select>
    <div class="hint" id="hint">显示 {summary['elements']} 条知识元</div>
  </div>
  <table><thead><tr><th>ID</th><th>知识元</th><th>类型</th><th>定义与著录</th><th>来源</th></tr></thead>
  <tbody id="elementTable"></tbody></table>
</section>

<section class="section">
  <div class="section-head"><div class="num">02</div><div class="title"><h2>关系索引</h2></div>
  <div class="desc">影响 / 提出 / 引证 / 演变 / 传播 / 批评 / 归属 / 应用，共 8 类。</div></div>
  <table><thead><tr><th>起点</th><th>关系</th><th>终点</th><th>证据摘要</th></tr></thead>
  <tbody id="relationTable"></tbody></table>
</section>

<section class="section">
  <div class="section-head"><div class="num">03</div><div class="title"><h2>来源清单</h2></div>
  <div class="desc">19 篇论文 + 21 章教材 + 2 张图像 + 1 份课程要求 + 6 条公开网络参照。</div></div>
  <table><thead><tr><th>ID</th><th>类型</th><th>题名</th><th>作者 / 年份</th><th>链接</th></tr></thead>
  <tbody id="sourceTable"></tbody></table>
</section>

<section class="section">
  <div class="section-head"><div class="num">04</div><div class="title"><h2>标准与边界</h2></div>
  <div class="desc"> Swiss Style 版式 · 极光工作台式双路检索 · 人工核验优先。</div></div>
  <div class="grid2">
    <div class="left panel">
      <h3>著录规则</h3>
      <p>知识元以“可独立引用、可回溯来源”为粒度；每条含 ID、标签、类型、定义、来源 ID、可信度与核验方式。来源 ID 指向 sources.json，禁止无来源条目入库。</p>
      <p>实体消歧：把“工艺美术运动”与“艺术与手工艺运动”分列并显式建立同一性关系，避免中英译名混用导致的关系断裂。</p>
      <p>剔除边界：6 篇扫描/加密 PDF 因文本层不可靠，仅保留在来源清单，不据此生成知识元；纯视觉素材仅在有著录时纳入。</p>
    </div>
    <div class="right panel">
      <h3>检索与图谱</h3>
      <p>索引页提供关键词与类型双路筛选（对应极光工作台的元数据精准检索思想）；动态图谱页以力导向散点呈现知识元与关系网络。</p>
      <p>关系类型：proposes 提出/阐释、cites 著录/引证、influences 影响、evolves_to 演变/转化、disseminates 传播、critiques 批评/回应、belongs_to 归属、applies 应用。</p>
      <p><a href="workbench.html"><b>打开知识元工作台 →</b></a><br><span class="muted">深色工作台：散点式动态图谱、分层筛选、详情检查器、五阶段管线回放。</span></p>
      <p><a href="mindmap.html">打开可交互知识元思维导图 →</a></p>
    </div>
  </div>
</section>
</div>
<footer class="footer"><div class="wrap">设计史论知识库 · Swiss Style 静态实现 · 数据与截图均可回溯到仓库内 JSON 与资料库节点。</div></footer>
<script>
""" + DATA_JS + """
const esc = s => String(s).replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const typeName = {
  person:'人物', concept:'概念', movement:'流派/运动', work:'作品/文献', context:'历史语境',
  method:'方法', institution:'机构', paper:'论文', chapter:'章节', image:'图像', course:'课程文件', web:'网络参照'
};
const labelOf = new Map(ELEMENTS.map(e => [e.id, e.label]));
const srcTitle = new Map(SOURCES.map(s => [s.id, s.title]));
function renderElements() {
  const q = document.getElementById('q').value.trim().toLowerCase();
  const t = document.getElementById('type').value;
  const rows = ELEMENTS.filter(e => {
    const hay = (e.label + e.definition + e.source_ids.join(' ')).toLowerCase();
    return (!q || hay.includes(q)) && (!t || e.type === t);
  });
  document.getElementById('hint').textContent = `显示 ${rows.length} 条知识元`;
  document.getElementById('elementTable').innerHTML = rows.map(e =>
    `<tr><td class="id">${e.id}</td><td><b>${esc(e.label)}</b></td><td class="type">${esc(typeName[e.type]||e.type)}</td>`+
    `<td>${esc(e.definition)}</td><td>${e.source_ids.map(s=>`<span class="tag">${esc(s)}</span>`).join('')}</td></tr>`
  ).join('');
}
function renderRelations() {
  const name = { proposes:'提出/阐释', cites:'著录/引证', influences:'影响', evolves_to:'演变/转化',
    disseminates:'传播', critiques:'批评/回应', belongs_to:'归属', applies:'应用' };
  document.getElementById('relationTable').innerHTML = RELATIONS.map(r =>
    `<tr><td>${esc(labelOf.get(r.source)||r.source)}</td><td class="type">${name[r.type]||r.type}</td>`+
    `<td>${esc(labelOf.get(r.target)||r.target)}</td><td>${esc(r.evidence)}</td></tr>`
  ).join('');
}
function renderSources() {
  document.getElementById('sourceTable').innerHTML = SOURCES.map(s =>
    `<tr><td class="id">${s.id}</td><td class="type">${esc(typeName[s.type]||s.type)}</td><td>${esc(s.title)}</td>`+
    `<td>${esc([s.author,s.year].filter(Boolean).join(' · '))}</td>`+
    `<td>${s.library_url||s.url ? `<a href="${esc(s.library_url||s.url)}" target="_blank" rel="noopener">打开</a>` : '—'}</td></tr>`
  ).join('');
}
const sel = document.getElementById('type');
[...new Set(ELEMENTS.map(e=>e.type))].forEach(t => {
  const o = document.createElement('option'); o.value = t; o.textContent = typeName[t]||t; sel.appendChild(o);
});
document.getElementById('q').addEventListener('input', renderElements);
sel.addEventListener('change', renderElements);
renderElements(); renderRelations(); renderSources();
</script>
</body>
</html>
"""

mindmap_body = HEAD + MAST + f"""<div class="wrap">
<div class="stats">
  <div class="stat"><b>{summary['elements']}</b><span>知识元节点</span></div>
  <div class="stat"><b>{summary['relations']}</b><span>关系连线</span></div>
  <div class="stat"><b>8</b><span>关系类型</span></div>
  <div class="stat"><b>LIVE</b><span>力导向动态布局</span></div>
</div>
<section class="section">
  <div class="section-head"><div class="num">05</div><div class="title"><h2>知识元动态图谱</h2></div>
  <div class="desc">拖拽节点、滚轮缩放、空白处平移；悬停高亮邻域，点击查看著录与来源。</div></div>
  <div class="toolbar">
    <input id="q" type="search" placeholder="检索知识元名称">
    <select id="reltype"><option value="">全部关系类型</option></select>
    <div class="hint"><button id="reset" style="border:1px solid #111;background:#fff;font:inherit;padding:8px 12px;cursor:pointer">重置视图</button>
    <button id="pause" style="border:1px solid #111;background:#fff;font:inherit;padding:8px 12px;cursor:pointer">暂停</button></div>
  </div>
  <div class="grid2">
    <div class="left panel" style="padding:0;overflow:hidden;background:#fff">
      <svg id="graph" viewBox="0 0 860 620" style="width:100%;height:620px;display:block;background:#fff;cursor:grab"></svg>
    </div>
    <div class="right panel">
      <h3>节点详情 <span class="badge">SELECT</span></h3>
      <div id="detail" class="note">点击任一散点查看知识元定义、来源 ID 与相邻关系。</div>
      <h3 style="margin-top:20px">类型图例</h3>
      <div id="legend"></div>
    </div>
  </div>
</section>
</div>
<footer class="footer"><div class="wrap">纯前端力导向实现 · 无外部依赖 · 数据来自 data/elements.json 与 data/relations.json。</div></footer>
<script>
""" + DATA_JS + """
const svg = document.getElementById('graph');
const NS = 'http://www.w3.org/2000/svg';
const colors = { person:'#111', concept:'#d8232a', movement:'#d8232a', work:'#111',
  context:'#6b6b6b', method:'#d8232a', institution:'#111' };
const typeName = { person:'人物', concept:'概念', movement:'流派/运动', work:'作品/文献', context:'历史语境', method:'方法', institution:'机构' };
const relName = { proposes:'提出/阐释', cites:'著录/引证', influences:'影响', evolves_to:'演变/转化',
  disseminates:'传播', critiques:'批评/回应', belongs_to:'归属', applies:'应用' };
const typeOrder = [...new Set(ELEMENTS.map(e=>e.type))];
const master = new Map(ELEMENTS.map(e=>[e.id,e]));

let view = {x:0,y:0,w:860,h:620};
let running = true, alpha = 1, dragging = null, panning = null, selected = null, hovered = null;
let activeRel = '', query = '';

const nodes = ELEMENTS.map((e,i)=>({
  id:e.id, label:e.label, type:e.type, data:e,
  x: 70 + (i%11)*72 + Math.random()*16, y: 60 + Math.floor(i/11)*110 + Math.random()*16,
  vx:0, vy:0, r: e.type==='concept'||e.type==='movement' ? 8 : 6
}));
const nodeMap = new Map(nodes.map(n=>[n.id,n]));
const links = RELATIONS.map(r=>({ ...r, s:nodeMap.get(r.source), t:nodeMap.get(r.target) })).filter(l=>l.s&&l.t);

const gLinks = document.createElementNS(NS,'g');
const gNodes = document.createElementNS(NS,'g');
svg.appendChild(gLinks); svg.appendChild(gNodes);

links.forEach(l=>{
  l.el = document.createElementNS(NS,'line');
  l.el.setAttribute('stroke','#c9c7c1'); l.el.setAttribute('stroke-width','1');
  gLinks.appendChild(l.el);
});
nodes.forEach(n=>{
  n.g = document.createElementNS(NS,'g');
  n.circle = document.createElementNS(NS,'circle');
  n.circle.setAttribute('r',n.r); n.circle.setAttribute('fill',colors[n.type]||'#111');
  n.circle.setAttribute('stroke','#fff'); n.circle.setAttribute('stroke-width','1.2');
  n.text = document.createElementNS(NS,'text');
  n.text.textContent = n.label;
  n.text.setAttribute('font-size','9'); n.text.setAttribute('fill','#111');
  n.text.setAttribute('paint-order','stroke'); n.text.setAttribute('stroke','#fff'); n.text.setAttribute('stroke-width','3');
  n.text.setAttribute('x', n.r+4); n.text.setAttribute('y',3);
  n.g.appendChild(n.circle); n.g.appendChild(n.text);
  n.g.style.cursor='pointer';
  gNodes.appendChild(n.g);
  n.g.addEventListener('pointerdown', ev=>{ ev.stopPropagation(); dragging=n; n.g.setPointerCapture(ev.pointerId); });
  n.g.addEventListener('pointerenter', ()=>{ hovered=n; alpha=Math.max(alpha,.35); paint(); });
  n.g.addEventListener('pointerleave', ()=>{ hovered=null; paint(); });
  n.g.addEventListener('click', ev=>{ ev.stopPropagation(); selected=n; showDetail(n); paint(); });
});

function visible(n){ return n.label.toLowerCase().includes(query); }
function linkedVisible(l){ return visible(l.s) && visible(l.t) && (!activeRel || l.type===activeRel); }

function tick(){
  if(running){
    alpha *= .992;
    for(let i=0;i<nodes.length;i++) for(let j=i+1;j<nodes.length;j++){
      const a=nodes[i], b=nodes[j];
      let dx=b.x-a.x, dy=b.y-a.y, d2=dx*dx+dy*dy+1;
      const f = 2600/d2 * alpha;
      const d = Math.sqrt(d2); dx/=d; dy/=d;
      a.vx-=dx*f; a.vy-=dy*f; b.vx+=dx*f; b.vy+=dy*f;
    }
    links.forEach(l=>{
      if(!linkedVisible(l)) return;
      const dx=l.t.x-l.s.x, dy=l.t.y-l.s.y, d=Math.sqrt(dx*dx+dy*dy)+.001;
      const f=(d-92)*.005*alpha;
      const ux=dx/d, uy=dy/d;
      l.s.vx+=ux*f; l.s.vy+=uy*f; l.t.vx-=ux*f; l.t.vy-=uy*f;
    });
    nodes.forEach(n=>{
      n.vx += (430-n.x)*.00018*alpha;
      n.vy += (310-n.y)*.00018*alpha;
      if(dragging===n){ n.vx=0; n.vy=0; return; }
      n.vx*=.82; n.vy*=.82;
      n.x+=n.vx; n.y+=n.vy;
      n.x=Math.max(20,Math.min(840,n.x)); n.y=Math.max(20,Math.min(600,n.y));
    });
    if(alpha<.005) alpha=.005;
  }
  paint();
  requestAnimationFrame(tick);
}

function paint(){
  svg.setAttribute('viewBox', `${view.x} ${view.y} ${view.w} ${view.h}`);
  links.forEach(l=>{
    const on = linkedVisible(l);
    const near = hovered && (l.s===hovered || l.t===hovered) || selected && (l.s===selected || l.t===selected);
    l.el.style.display = on ? '' : 'none';
    l.el.setAttribute('x1',l.s.x); l.el.setAttribute('y1',l.s.y);
    l.el.setAttribute('x2',l.t.x); l.el.setAttribute('y2',l.t.y);
    l.el.setAttribute('stroke', near ? '#d8232a' : '#c9c7c1');
    l.el.setAttribute('stroke-width', near ? '2' : '1');
  });
  nodes.forEach(n=>{
    n.g.style.display = visible(n) ? '' : 'none';
    n.g.setAttribute('transform',`translate(${n.x},${n.y})`);
    const near = hovered && (n===hovered || links.some(l=>linkedVisible(l)&&(l.s===hovered&&l.t===n||l.t===hovered&&l.s===n)))
              || selected && (n===selected || links.some(l=>linkedVisible(l)&&(l.s===selected&&l.t===n||l.t===selected&&l.s===n)));
    n.circle.setAttribute('stroke', near ? '#d8232a' : '#fff');
    n.circle.setAttribute('stroke-width', near ? '3' : '1.2');
    n.text.setAttribute('font-weight', near ? '700' : '400');
  });
}

function showDetail(n){
  const outs = links.filter(l=>l.s===n);
  const ins = links.filter(l=>l.t===n);
  const li = arr => arr.slice(0,8).map(l=>`<li>${relName[l.type]||l.type} → ${esc(l.t===n?l.s.label:l.t.label)}<br><span class="note">${esc(l.evidence)}</span></li>`).join('');
  document.getElementById('detail').innerHTML =
    `<h3>${esc(n.label)}</h3><p><span class="badge">${esc(typeName[n.type]||n.type)}</span> ${n.id}</p>`+
    `<p>${esc(n.data.definition)}</p><p class="note">来源：${n.data.source_ids.map(esc).join(' · ')}<br>核验：${esc(n.data.verification)}</p>`+
    `<p><b>出边 ${outs.length}</b> / <b>入边 ${ins.length}</b></p><ul>${li(outs.concat(ins))}</ul>`;
}
const esc = s => String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));

function toSvg(ev){ const p=svg.createSVGPoint(); p.x=ev.clientX; p.y=ev.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); }
svg.addEventListener('pointermove', ev=>{
  if(dragging){ const p=toSvg(ev); dragging.x=p.x; dragging.y=p.y; alpha=Math.max(alpha,.3); }
  else if(panning){ const p=toSvg(ev); view.x=panning.vx-(p.x-panning.px); view.y=panning.vy-(p.y-panning.py); }
});
svg.addEventListener('pointerdown', ev=>{ if(ev.target===svg || ev.target.parentNode===svg){ const p=toSvg(ev); panning={px:p.x,py:p.y,vx:view.x,vy:view.y}; } });
window.addEventListener('pointerup', ()=>{ dragging=null; panning=null; });
svg.addEventListener('wheel', ev=>{
  ev.preventDefault(); const p=toSvg(ev);
  const k = ev.deltaY>0 ? 1.12 : .89;
  const nw = Math.max(260,Math.min(1800,view.w*k)), nh = nw*view.h/view.w;
  view.x = p.x-(p.x-view.x)*(nw/view.w); view.y = p.y-(p.y-view.y)*(nh/view.h);
  view.w=nw; view.h=nh;
},{passive:false});

const rt = document.getElementById('reltype');
[...new Set(RELATIONS.map(r=>r.type))].forEach(t=>{
  const o=document.createElement('option'); o.value=t; o.textContent=relName[t]||t; rt.appendChild(o);
});
rt.addEventListener('change',()=>{ activeRel=rt.value; alpha=Math.max(alpha,.4); });
document.getElementById('q').addEventListener('input',ev=>{
  query = ev.target.value.trim().toLowerCase();
  alpha=Math.max(alpha,.4);
});
document.getElementById('reset').addEventListener('click',()=>{ view={x:0,y:0,w:860,h:620}; alpha=1; selected=null; document.getElementById('detail').textContent='点击任一散点查看知识元定义、来源 ID 与相邻关系。'; });
document.getElementById('pause').addEventListener('click',ev=>{ running=!running; ev.target.textContent=running?'暂停':'继续'; });
document.getElementById('legend').innerHTML = typeOrder.map(t=>`<p><span style="display:inline-block;width:10px;height:10px;background:${colors[t]||'#111'};margin-right:8px"></span>${esc(typeName[t]||t)}</p>`).join('');
tick();
</script>
</body>
</html>
"""

(ROOT / "index.html").write_text(index_body, encoding="utf-8")
(ROOT / "mindmap.html").write_text(mindmap_body, encoding="utf-8")
print("SITE_OK", len(index_body), len(mindmap_body))
