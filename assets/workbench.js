/* MORRIS Workbench — deterministic local scene, no API calls, no external resources. */
'use strict';
(function(){
const $ = s => document.querySelector(s);
const $$ = s => Array.from(document.querySelectorAll(s));
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const clamp = (v,a,b) => Math.max(a,Math.min(b,v));
const REDUCED = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- icon set ---------- */
const ICONS = {
  search:'<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/>',
  help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 4 2c-1 .8-1.5 1.2-1.5 2.5"/><circle cx="12" cy="17" r=".6" fill="currentColor" stroke="none"/>',
  play:'<path d="M7 4.5 19 12 7 19.5z" fill="currentColor" stroke="none"/>',
  pause:'<path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor" stroke="none"/>',
  replay:'<path d="M4 11a8 8 0 1 1 2.4 6"/><path d="M4 5v6h6"/>',
  more:'<circle cx="5" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.4" fill="currentColor" stroke="none"/><circle cx="19" cy="12" r="1.4" fill="currentColor" stroke="none"/>',
  fit:'<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
  download:'<path d="M12 3v12m0 0 4-4m-4 4-4-4M4 18v2h16v-2"/>',
  panels:'<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 15h18M9 15v5"/>',
  locate:'<circle cx="12" cy="12" r="3"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3"/>',
  minus:'<path d="M5 12h14"/>', plus:'<path d="M5 12h14M12 5v14"/>',
  chevron:'<path d="m7 10 5 5 5-5"/>', close:'<path d="M5 5l14 14M19 5 5 19"/>',
  node:'<circle cx="12" cy="12" r="3"/><circle cx="5" cy="5" r="2"/><circle cx="19" cy="5" r="2"/><path d="m7 7 3 3m7-3-3 3"/>',
  link:'<path d="M9 15 15 9M7 12l-2 2a3 3 0 0 0 4 4l2-2m6-8 2-2a3 3 0 0 0-4-4l-2 2"/>',
  source:'<path d="M5 4h11l3 3v13H5z"/><path d="M8 10h8M8 14h8"/>'
};
function I(name){return `<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[name]||''}</svg>`;}
$$('[data-icon]').forEach(el=>{el.innerHTML=I(el.dataset.icon);});

/* ---------- metadata ---------- */
const TYPE_META = {
  person:{zh:'人物',en:'PERSON',color:'#35D9FF',ink:'#021824'},
  concept:{zh:'观念',en:'CONCEPT',color:'#9570FF',ink:'#FFFFFF'},
  movement:{zh:'流派 / 运动',en:'MOVEMENT',color:'#E56ED8',ink:'#200616'},
  method:{zh:'方法',en:'METHOD',color:'#32E3BC',ink:'#021B20'},
  context:{zh:'语境',en:'CONTEXT',color:'#8CDFFE',ink:'#05242F'},
  institution:{zh:'机构',en:'INSTITUTION',color:'#F4C768',ink:'#201606'},
  work:{zh:'作品 / 文献',en:'WORK',color:'#769AFF',ink:'#FFFFFF'}
};
const REL_META = {
  proposes:{zh:'提出 / 阐释',en:'PROPOSES',color:'#35D9FF'},
  cites:{zh:'著录 / 引证',en:'CITES',color:'#8CDFFE'},
  influences:{zh:'影响',en:'INFLUENCES',color:'#9570FF'},
  evolves_to:{zh:'演变 / 转化',en:'EVOLVES TO',color:'#32E3BC'},
  disseminates:{zh:'传播',en:'DISSEMINATES',color:'#F4C768'},
  critiques:{zh:'批评 / 回应',en:'CRITIQUES',color:'#FF7D96'},
  belongs_to:{zh:'归属',en:'BELONGS TO',color:'#769AFF'},
  applies:{zh:'应用',en:'APPLIES',color:'#E56ED8'}
};
const SCOPE_META = {
  core_history:{zh:'核心史论',en:'CORE HISTORY',color:'#35D9FF'},
  course:{zh:'课程要求',en:'COURSE',color:'#F4C768'},
  swiss_reference:{zh:'版式参照',en:'SWISS REFERENCE',color:'#E56ED8'},
  system_method:{zh:'系统方法',en:'SYSTEM METHOD',color:'#9570FF'}
};
const LAYERS = [
  ['KU','知识元','85 条已落地'],['Topic','主题','≥2 KU 共现'],
  ['Theme','问题群','主题反复共现'],['Dimension','分析轴','问题群共享'],
  ['Domain','问题域','分析轴聚合']
];
const PHASES = [
  {id:'sources',start:0,end:4.5,zh:'来源登记',en:'SOURCES',note:'54 条来源已登记，核验每个知识元的可回溯路径。'},
  {id:'elements',start:4.5,end:9,zh:'知识元提炼',en:'ELEMENTS',note:'85 条知识元按类型浮现：人物、观念、流派、方法等。'},
  {id:'relations',start:9,end:14,zh:'关系建立',en:'RELATIONS',note:'126 条受控谓词连接知识元，端点不得悬挂。'},
  {id:'structure',start:14,end:19.5,zh:'结构涌现',en:'STRUCTURE',note:'按范围分层观察：史论 / 课程 / 版式参照 / 系统方法。'},
  {id:'present',start:19.5,end:24,zh:'呈现',en:'PRESENT',note:'完整图谱与统计；结构层为语义示意，不写死归属。'}
];
const DURATION = 24;

/* ---------- data ---------- */
const sourceMap = new Map(SOURCES.map(s=>[s.id,s]));
const elementMap = new Map(ELEMENTS.map(e=>[e.id,e]));
const degree = new Map(ELEMENTS.map(e=>[e.id,0]));
RELATIONS.forEach(r=>{degree.set(r.source,(degree.get(r.source)||0)+1);degree.set(r.target,(degree.get(r.target)||0)+1);});
const srcCount = e => (e.source_ids||[]).length;

/* ---------- state ---------- */
const S = {
  view:'graph', time:0, playing:false, speed:1, runId:'MR-LOCAL',
  phaseIndex:0, lastPhase:-1, cam:{x:0,y:0,k:1},
  selected:new Set(), hovered:null, inspector:false,
  typeFilter:'', relFilter:'', scopeFilter:'all', query:'',
  dockVisible:true, reduced:REDUCED, raf:0, frames:0,
  drag:null, dragMoved:false, dragFrom:null, userCam:false
};

/* ---------- graph model ---------- */
let W=0,H=0,DPR=1;
let seed = 2468;
const rnd = () => ((seed = (seed*1664525+1013904223)>>>0)/4294967296);
const nodes = ELEMENTS.map((e,i)=>({
  id:e.id,data:e,label:e.label,type:e.type,scope:e.scope,
  x:0,y:0,vx:0,vy:0,r:9+Math.min(9,degree.get(e.id)*0.9),
  deg:degree.get(e.id), el:null, degVisible:0
}));
const nodeMap = new Map(nodes.map(n=>[n.id,n]));
const links = RELATIONS.map((r,i)=>({...r,i,s:nodeMap.get(r.source),t:nodeMap.get(r.target)})).filter(l=>l.s&&l.t);
links.forEach(l=>{l.s.degVisible++;l.t.degVisible++;});
function scatter(){
  const cx=(W||1200)/2, cy=(H||600)/2;
  nodes.forEach((n,i)=>{
    const a = i*2.399963, rad = 30+Math.sqrt(i)*26;
    n.x = cx+Math.cos(a)*rad+(rnd()-.5)*10;
    n.y = cy+Math.sin(a)*rad+(rnd()-.5)*10;
    n.vx=0;n.vy=0;
  });
}
scatter();
let alpha = 1;

/* ---------- canvas & stage ---------- */
const stage=$('#stage'), world=$('#nodeWorld'), base=$('#baseCanvas'), signal=$('#signalCanvas');
const bctx=base.getContext('2d'), sctx=signal.getContext('2d');
function resize(){
  const r=stage.getBoundingClientRect();
  W=Math.max(1,Math.round(r.width));H=Math.max(1,Math.round(r.height));DPR=Math.min(2,devicePixelRatio||1);
  [base,signal].forEach(c=>{c.width=Math.round(W*DPR);c.height=Math.round(H*DPR);});
  [bctx,sctx].forEach(c=>{c.setTransform(DPR,0,0,DPR,0,0);});
}
let fitTimer=0;
new ResizeObserver(()=>{resize();clearTimeout(fitTimer);fitTimer=setTimeout(()=>{if(!S.userCam)fitView();},180);}).observe(stage);
resize();

/* ---------- visibility / filtering ---------- */
function nodeVisible(n){
  if(S.typeFilter && n.type!==S.typeFilter) return false;
  if(S.scopeFilter!=='all' && n.scope!==S.scopeFilter) return false;
  return true;
}
function linkVisible(l){return nodeVisible(l.s)&&nodeVisible(l.t)&&(!S.relFilter||l.type===S.relFilter);}
function phaseAt(t){return clamp(PHASES.findIndex(p=>t>=p.start&&t<p.end),0,PHASES.length-1);}
function focusIds(t){
  const i=phaseAt(t);
  if(t<=0) return null;
  if(i===0){const ids=nodes.filter(n=>srcCount(n.data)>=6).map(n=>n.id);return new Set(ids);}
  if(i===1){const ids=nodes.filter(n=>['person','movement'].includes(n.type)).map(n=>n.id);return new Set(ids);}
  if(i===2){const ids=nodes.filter(n=>n.deg>=6).map(n=>n.id);return new Set(ids);}
  if(i===3){
    const scopes=Object.keys(SCOPE_META);
    const k=clamp(Math.floor((t-PHASES[3].start)/((PHASES[3].end-PHASES[3].start)/scopes.length)),0,scopes.length-1);
    return new Set(nodes.filter(n=>n.scope===scopes[k]).map(n=>n.id));
  }
  return null;
}

/* ---------- build node DOM ---------- */
function buildNodes(){
  world.innerHTML='';
  nodes.forEach(n=>{
    const meta=TYPE_META[n.type]||{color:'#8CDFFE',ink:'#04202B',zh:n.type,en:n.type.toUpperCase()};
    const el=document.createElement('div');
    el.className='node'+(n.deg<5?' compact':'');
    el.tabIndex=0;
    el.setAttribute('role','button');
    el.setAttribute('aria-label',`${n.label}，${meta.zh}，${n.deg} 条关系，${srcCount(n.data)} 条来源`);
    el.style.setProperty('--node-color',meta.color);
    el.style.setProperty('--node-edge',meta.color+'88');
    el.style.setProperty('--node-ink',meta.ink);
    el.innerHTML=`<div class="node-header"><span class="node-badge">${esc(n.id.toUpperCase())}</span>${esc(meta.zh)}</div><div class="node-title">${esc(n.label)}</div>`;
    el.addEventListener('pointerdown',ev=>{ev.stopPropagation();S.drag=n;S.dragMoved=false;S.dragFrom={x:ev.clientX,y:ev.clientY};n.vx=0;n.vy=0;alpha=Math.max(alpha,.4);el.setPointerCapture(ev.pointerId);});
    el.addEventListener('pointerenter',()=>{S.hovered=n;alpha=Math.max(alpha,.3);showTooltip(n);});
    el.addEventListener('pointerleave',()=>{S.hovered=null;$('#tooltip').hidden=true;});
    el.addEventListener('click',ev=>{ev.stopPropagation();if(S.dragMoved)return;toggleSelect(n,ev.shiftKey);});
    el.addEventListener('dblclick',ev=>{ev.stopPropagation();locateNode(n.id,true);});
    el.addEventListener('focus',()=>{S.hovered=n;showTooltip(n);});
    el.addEventListener('blur',()=>{if(S.hovered===n)S.hovered=null;$('#tooltip').hidden=true;});
    el.addEventListener('keydown',ev=>{
      if(ev.key==='Enter'||ev.code==='Space'){ev.preventDefault();ev.stopPropagation();locateNode(n.id,true);}
    });
    n.el=el;world.appendChild(el);
  });
}
function showTooltip(n){
  const tip=$('#tooltip');
  tip.innerHTML=`<b>${esc(n.label)}</b> · ${esc(TYPE_META[n.type]?.zh||n.type)}<br><span class="muted">${esc(SCOPE_META[n.scope]?.zh||n.scope)} · ${n.deg} 条关系 · ${srcCount(n.data)} 条来源</span>`;
  const p=toScreen(n);
  tip.style.left=clamp(p.x+18,8,Math.max(8,W-310))+'px';tip.style.top=clamp(p.y+16,8,Math.max(8,H-90))+'px';tip.hidden=false;
}

/* ---------- physics ---------- */
const nodeHalf=n=>({w:Math.min(114,n.label.length*11+16)/2+3,h:(n.deg<5?11:20)});
function separate(a,b){
  const A=nodeHalf(a),B=nodeHalf(b);
  const dx=b.x-a.x,dy=b.y-a.y;
  const ox=A.w+B.w-Math.abs(dx),oy=A.h+B.h-Math.abs(dy);
  if(ox<=0||oy<=0)return;
  const s=.22;
  if(ox/A.w<oy/A.h){
    const m=(dx<0?-1:1)*ox*s*.5;a.x-=m;b.x+=m;
  }else{
    const m=(dy<0?-1:1)*oy*s*.5;a.y-=m;b.y+=m;
  }
}
function physics(){
  if(S.reduced) return;
  alpha=Math.max(.004,alpha*.989);
  const vis=nodes.filter(nodeVisible);
  for(let i=0;i<vis.length;i++) for(let j=i+1;j<vis.length;j++){
    const a=vis[i],b=vis[j];
    let dx=b.x-a.x,dy=b.y-a.y,d2=dx*dx+dy*dy+1;
    if(d2>360000) continue;
    const d=Math.sqrt(d2);
    const f=(7600/d2)*alpha;
    dx/=d;dy/=d;
    a.vx-=dx*f;a.vy-=dy*f;b.vx+=dx*f;b.vy+=dy*f;
    separate(a,b);
  }
  links.forEach(l=>{
    if(!linkVisible(l)) return;
    const dx=l.t.x-l.s.x,dy=l.t.y-l.s.y,d=Math.sqrt(dx*dx+dy*dy)+.001;
    const rest=168+Math.min(56,(l.s.deg+l.t.deg)*2);
    const f=(d-rest)*.0042*alpha,ux=dx/d,uy=dy/d;
    l.s.vx+=ux*f;l.s.vy+=uy*f;l.t.vx-=ux*f;l.t.vy-=uy*f;
  });
  vis.forEach(n=>{
    n.vx+=(W/2-n.x)*.00016*alpha;n.vy+=(H/2-n.y)*.00016*alpha;
    if(S.drag===n){n.vx=0;n.vy=0;return;}
    n.vx*=.82;n.vy*=.82;n.x+=n.vx;n.y+=n.vy;
    n.x=clamp(n.x,30,Math.max(30,W-30));n.y=clamp(n.y,30,Math.max(30,H-30));
  });
}

function presettle(steps=140){
  const keep=S.time;S.time=0;
  for(let i=0;i<steps;i++){alpha=.92;physics();}
  alpha=.5;S.time=keep;
}

/* ---------- render ---------- */
const toScreen=n=>({x:n.x*S.cam.k+S.cam.x,y:n.y*S.cam.k+S.cam.y});
const fromScreen=(x,y)=>({x:(x-S.cam.x)/S.cam.k,y:(y-S.cam.y)/S.cam.k});
const neighbors=new Set();
function computeNeighbors(){
  neighbors.clear();
  const targets=S.selected.size?S.selected:(S.hovered?new Set([S.hovered.id]):new Set());
  targets.forEach(id=>{links.forEach(l=>{if(linkVisible(l)&&l.s.id===id)neighbors.add(l.t.id);if(linkVisible(l)&&l.t.id===id)neighbors.add(l.s.id);});});
}
function render(){
  S.frames++;
  const live=S.view==='graph'&&!document.hidden;
  if(live)physics();
  computeNeighbors();
  const focus=focusIds(S.time), active=S.time>0;
  bctx.clearRect(0,0,W,H);sctx.clearRect(0,0,W,H);
  links.forEach(l=>{
    if(!linkVisible(l))return;
    const a=toScreen(l.s),b=toScreen(l.t);
    const near=(S.selected.has(l.s.id)||S.selected.has(l.t.id)||S.hovered===l.s||S.hovered===l.t);
    const inFocus=!active||!focus||focus.has(l.s.id)||focus.has(l.t.id);
    bctx.beginPath();bctx.moveTo(a.x,a.y);bctx.lineTo(b.x,b.y);
    bctx.strokeStyle=(REL_META[l.type]?.color||'#8CDFFE');
    bctx.globalAlpha=inFocus?(near?.7:.24):.06;
    bctx.lineWidth=near?1.7:.9;bctx.stroke();
    if(near&&inFocus){
      sctx.beginPath();sctx.moveTo(a.x,a.y);
      const mx=(a.x+b.x)/2+(b.y-a.y)*.08,my=(a.y+b.y)/2-(b.x-a.x)*.08;
      sctx.quadraticCurveTo(mx,my,b.x,b.y);
      sctx.strokeStyle=REL_META[l.type]?.color||'#35D9FF';sctx.globalAlpha=.9;sctx.lineWidth=1.8;sctx.stroke();
      const p=.5+.5*Math.sin(S.time*2+l.i);
      const px=(1-p)*(1-p)*a.x+2*(1-p)*p*mx+p*p*b.x;
      const py=(1-p)*(1-p)*a.y+2*(1-p)*p*my+p*p*b.y;
      sctx.beginPath();sctx.arc(px,py,2.4,0,Math.PI*2);sctx.fillStyle='#fff';sctx.globalAlpha=.9;sctx.fill();
    }
  });
  bctx.globalAlpha=1;sctx.globalAlpha=1;
  nodes.forEach(n=>{
    const vis=nodeVisible(n);n.el.hidden=!vis;if(!vis)return;
    const p=toScreen(n);
    n.el.style.left=p.x+'px';n.el.style.top=p.y+'px';
    const inFocus=!active||!focus||focus.has(n.id);
    n.el.classList.toggle('dim',!inFocus);
    const near=neighbors.has(n.id)||S.selected.has(n.id)||S.hovered===n;
    n.el.classList.toggle('selected',S.selected.has(n.id));
    n.el.classList.toggle('faded',S.selected.size>0&&!near);
    n.el.style.zIndex=near?'6':(inFocus?'4':'2');
  });
  S.raf=requestAnimationFrame(render);
}

/* ---------- camera ---------- */
function fitView(){
  const vis=nodes.filter(nodeVisible);if(!vis.length)return;
  const xs=vis.map(n=>n.x),ys=vis.map(n=>n.y);
  const minx=Math.min(...xs)-60,maxx=Math.max(...xs)+60,miny=Math.min(...ys)-50,maxy=Math.max(...ys)+50;
  const k=clamp(Math.min(W/(maxx-minx),H/(maxy-miny)),.28,1.8);
  S.cam.k=k;S.cam.x=W/2-((minx+maxx)/2)*k;S.cam.y=H/2-((miny+maxy)/2)*k;
  $('#zoomLabel').textContent=Math.round(k*100)+'%';
}
function zoomBy(f,cx=W/2,cy=H/2){
  S.userCam=true;
  const nk=clamp(S.cam.k*f,.22,3);
  S.cam.x=cx-(cx-S.cam.x)*(nk/S.cam.k);S.cam.y=cy-(cy-S.cam.y)*(nk/S.cam.k);
  S.cam.k=nk;$('#zoomLabel').textContent=Math.round(nk*100)+'%';
}
function locateNode(id,focus=false){
  const n=nodeMap.get(id);if(!n)return;
  if(S.typeFilter&&S.typeFilter!==n.type)setTypeFilter('');
  if(S.scopeFilter!=='all'&&S.scopeFilter!==n.scope)setScopeFilter('all');
  S.userCam=true;S.cam.x=W/2-n.x*S.cam.k;S.cam.y=H/2-n.y*S.cam.k;
  if(focus){selectOnly(n);openInspector();}
  alpha=Math.max(alpha,.3);
}

/* ---------- selection / inspector ---------- */
function toggleSelect(n,add){
  if(!add)S.selected.clear();
  if(S.selected.has(n.id)&&add)S.selected.delete(n.id);else S.selected.add(n.id);
  updateSelectionInfo();
  if(S.selected.size)openInspector();else closeInspector();
}
function selectOnly(n){S.selected.clear();S.selected.add(n.id);updateSelectionInfo();}
function updateSelectionInfo(){
  const el=$('#selectionInfo');
  if(S.selected.size){el.hidden=false;el.textContent=`已选 ${S.selected.size} 个知识元 · 查看详情`;}
  else el.hidden=true;
}
function openInspector(){S.inspector=true;$('#inspector').hidden=false;renderInspector();}
function closeInspector(){S.inspector=false;$('#inspector').hidden=true;}
function renderInspector(){
  const host=$('#inspector');
  const id=[...S.selected][0],n=nodeMap.get(id);
  if(!n){host.innerHTML='<div class="inspector-header"><h2>知识元详情</h2></div><div class="inspector-content empty-state">未选中知识元。点击画布中的节点查看定义、来源与关系。</div>';return;}
  const e=n.data,tm=TYPE_META[n.type]||{},sm=SCOPE_META[n.scope]||{};
  const outs=links.filter(l=>l.s===n),ins=links.filter(l=>l.t===n);
  const conf=e.confidence||'—';
  const srcHtml=(e.source_ids||[]).map(sid=>{
    const s=sourceMap.get(sid);
    if(!s)return `<span>${esc(sid)}</span>`;
    const href=s.library_url||s.url;
    const body=`<b>${esc(s.title)}</b><small>${esc(s.type)} · ${esc(s.author||'作者待补')} · ${esc(s.year||'年份待补')}</small>`;
    return href?`<a href="${esc(href)}" target="_blank" rel="noopener">${body}</a>`:`<span>${body}</span>`;
  }).join('')||'<div class="empty-state">无来源记录</div>';
  const relRows=arr=>arr.slice(0,10).map(l=>{
    const other=l.s===n?l.t:l.s,rm=REL_META[l.type]||{};
    return `<button class="rel-row" data-node="${esc(other.id)}"><em style="color:${rm.color}">${esc(rm.zh||l.type)}</em>${esc(other.label)}<small>${esc(l.evidence||'')}</small></button>`;
  }).join('')||'<div class="empty-state">无</div>';
  host.innerHTML=`
    <div class="inspector-header"><div><h2>知识元详情</h2><small>ELEMENT INSPECTOR</small></div><button id="inspectorClose" class="icon-button small" aria-label="关闭详情">${I('close')}</button></div>
    <div class="inspector-content">
      <div class="inspector-id">${esc(e.id)}</div>
      <h3 style="font-size:17px;font-weight:600;margin:5px 0 8px">${esc(e.label)}</h3>
      <div style="margin-bottom:12px"><span class="chip" style="color:${tm.color}">${esc(tm.zh||e.type)}</span><span class="chip" style="color:${sm.color}">${esc(sm.zh||e.scope)}</span><span class="chip conf-${esc(conf)}">${esc(conf)}</span></div>
      <p class="inspector-desc">${esc(e.definition||'')}</p>
      <dl class="kv"><dt>置信度</dt><dd class="conf-${esc(conf)}">${esc(conf)}</dd><dt>核验</dt><dd>${esc(e.verification||'未记录')}</dd><dt>关系度</dt><dd>${n.deg} 条（出 ${outs.length} / 入 ${ins.length}）</dd><dt>来源数</dt><dd>${srcCount(e)} 条</dd></dl>
      <h4 style="font-size:11px;color:var(--cyan);margin:0 0 7px">证据来源 / SOURCES</h4><div class="source-list">${srcHtml}</div>
      <div class="rel-section"><h4>出边 / OUTBOUND (${outs.length})</h4>${relRows(outs)}</div>
      <div class="rel-section"><h4>入边 / INBOUND (${ins.length})</h4>${relRows(ins)}</div>
    </div>`;
  $('#inspectorClose').onclick=closeInspector;
  host.querySelectorAll('[data-node]').forEach(b=>b.onclick=()=>locateNode(b.dataset.node,true));
}

/* ---------- filters & sidebars ---------- */
function setTypeFilter(v){
  S.typeFilter=(S.typeFilter===v?'':v);
  $$('#typeFilters .filter-chip').forEach(b=>b.classList.toggle('active',b.dataset.type===S.typeFilter));
  alpha=Math.max(alpha,.5);updateMetrics();if(S.selected.size&&!nodeVisible(nodeMap.get([...S.selected][0])))closeInspector();
}
function setRelFilter(v){
  S.relFilter=(S.relFilter===v?'':v);
  $$('#relFilters .filter-chip').forEach(b=>b.classList.toggle('active',b.dataset.rel===S.relFilter));
  updateMetrics();
}
function setScopeFilter(v){
  S.scopeFilter=v;$('#scopePicker').value=v;
  alpha=Math.max(alpha,.5);updateMetrics();
}
function buildSidebars(){
  $('#layerStack').innerHTML=LAYERS.map((l,i)=>`<div class="layer-item"><span class="layer-id mono">0${i+1}</span><div><b>${esc(l[0])}</b> · ${esc(l[1])}</div><small>${esc(l[2])}</small></div>`).join('');
  const types=Object.entries(TYPE_META).map(([k,v])=>({k,...v,n:nodes.filter(n=>n.type===k).length})).sort((a,b)=>b.n-a.n);
  $('#typeFilters').innerHTML=types.map(t=>`<button class="filter-chip" data-type="${esc(t.k)}"><i class="swatch" style="--c:${t.color}"></i><span>${esc(t.zh)}</span><span class="count">${t.n}</span></button>`).join('');
  $$('#typeFilters .filter-chip').forEach(b=>b.onclick=()=>setTypeFilter(b.dataset.type));
  const rels=Object.entries(REL_META).map(([k,v])=>({k,...v,n:links.filter(l=>l.type===k).length})).sort((a,b)=>b.n-a.n);
  $('#relFilters').innerHTML=rels.map(r=>`<button class="filter-chip" data-rel="${esc(r.k)}"><i class="swatch" style="--c:${r.color}"></i><span>${esc(r.zh)}</span><span class="count">${r.n}</span></button>`).join('');
  $$('#relFilters .filter-chip').forEach(b=>b.onclick=()=>setRelFilter(b.dataset.rel));
  $('#legendPanel').innerHTML=`<div style="font:9px var(--mono);letter-spacing:1.5px;color:var(--cyan);margin-bottom:10px">ELEMENT TYPES / 知识元类型</div>`+
    types.map(t=>`<div class="legend-item"><i style="--c:${t.color}"></i><span>${esc(t.zh)} <span class="muted">${t.n}</span></span></div>`).join('')+
    `<div style="font:9px var(--mono);letter-spacing:1.5px;color:var(--cyan);margin:12px 0 8px">SCOPES / 范围</div>`+
    Object.entries(SCOPE_META).map(([k,v])=>`<div class="legend-item"><i style="--c:${v.color}"></i><span>${esc(v.zh)}</span></div>`).join('')+
    `<p>颜色标识类型；高亮曲线标识当前选中或悬停节点的关系路径。节点大小为关系度。</p>`;
  const picker=$('#scopePicker');
  Array.from(picker.options).forEach(o=>{
    if(o.value==='all')return;
    const n=ELEMENTS.filter(e=>e.scope===o.value).length;
    o.textContent=`${SCOPE_META[o.value]?.zh||o.value} · ${n}`;
  });
}
function updateMetrics(){
  const vn=nodes.filter(nodeVisible).length,ln=links.filter(linkVisible).length;
  $('#graphMetrics').innerHTML=`<span>知识元 <b>${vn}</b> / ${nodes.length}</span><i class="metric-divider"></i><span>关系 <b>${ln}</b> / ${links.length}</span><i class="metric-divider"></i><span>来源 <b>${SOURCES.length}</b></span><i class="metric-divider"></i><span class="run-id">${esc(S.runId)}</span>`;
  renderDockStats();
}
function renderDockStats(){
  const vn=nodes.filter(nodeVisible).length,ln=links.filter(linkVisible).length;
  const el=$('#statsBody');if(!el)return;
  el.innerHTML=`<div class="stat-grid"><div class="stat-cell"><b>${vn}</b><span>可见知识元 / VISIBLE KU</span></div><div class="stat-cell"><b>${ln}</b><span>可见关系 / LINKS</span></div><div class="stat-cell"><b>${Object.keys(SUMMARY.elements_by_type).length}</b><span>类型 / TYPES</span></div><div class="stat-cell"><b>${Object.keys(SUMMARY.relations_by_type).length}</b><span>谓词 / PREDICATES</span></div></div>`;
}
function renderDock(){
  const phase=PHASES[S.phaseIndex];
  const logs=[
    ['00.0','INFO',`登记来源 ${SOURCES.length} 条；独立性按来源分层`],
    ['04.5','INFO',`知识元 ${ELEMENTS.length} 条过准入，按类型建卡`],
    ['09.0','INFO',`关系 ${RELATIONS.length} 条经端点校验，无悬挂`],
    ['14.0','WARN','结构层为语义示意，不写死 KU 归属'],
    ['19.5','INFO','呈现层：索引 / 图谱 / 统计一致']
  ];
  $('#logBody').innerHTML=logs.map((l,i)=>`<div class="log-row"><span class="log-time">${l[0]}</span><span class="log-level ${i<=S.phaseIndex?'':'muted'}">${l[1]}</span><span class="log-message">${esc(l[2])}</span></div>`).join('')+
    `<div class="log-row"><span class="log-time">${S.time.toFixed(1)}</span><span class="log-level">${esc(phase.en.slice(0,4))}</span><span class="log-message">当前阶段 · ${esc(phase.zh)}</span></div>`;
  const max=Math.max(...Object.values(SUMMARY.relations_by_type));
  $('#predicateBody').innerHTML=Object.entries(SUMMARY.relations_by_type).sort((a,b)=>b[1]-a[1]).map(([k,v])=>{
    const rm=REL_META[k]||{};
    return `<div class="rel-type-row"><span class="label">${esc(rm.zh||k)}</span><span class="bar" style="--c:${rm.color||'#497cff'};width:${Math.round(v/max*110)}px"></span><span class="num">${v}</span></div>`;
  }).join('');
  renderDockStats();
}

/* ---------- playback ---------- */
function phaseAtTime(t){return phaseAt(t);}
function setPhaseUI(){
  const i=phaseAtTime(S.time),p=PHASES[i];
  S.phaseIndex=i;
  $('#phaseNumber').textContent=String(i+1).padStart(2,'0');
  $('#phaseTitle').innerHTML=`${esc(p.zh)} <small>${esc(p.en)}</small>`;
  $('#phaseNote').textContent=p.note;
  if(i!==S.lastPhase){S.lastPhase=i;renderDock();}
}
function seek(t){
  S.time=clamp(t,0,DURATION);
  const i=phaseAt(S.time);S.phaseIndex=i;
  $('#timeline').value=S.time;
  $('#timeline').style.background=`linear-gradient(to right,#35d9ff ${S.time/DURATION*100}%,#253d54 ${S.time/DURATION*100}%)`;
  $('#timeLabel').innerHTML=`${S.time.toFixed(1)} <span>/ ${DURATION.toFixed(1)}s</span>`;
  $('#timeline').setAttribute('aria-valuetext',`${S.time.toFixed(1)}秒，${PHASES[i]?.zh||''}`);
  setPhaseUI();
}
function togglePlay(){
  if(S.playing){S.playing=false;logState();return;}
  if(S.time>=DURATION)seek(0);
  S.selected.clear();updateSelectionInfo();closeInspector();
  S.playing=true;S.lastPhase=-1;logState();
}
function replay(){S.playing=false;seek(0);S.playing=true;S.lastPhase=-1;logState();}
function logState(){
  $('#playbackState').textContent=S.playing?'PLAYING':(S.time===0?'READY':(S.time>=DURATION?'COMPLETE':'PAUSED'));
  $('#playbackState').classList.toggle('playing',S.playing);
  $('#playButton').innerHTML=`${I(S.playing?'pause':'play')}<span class="play-label">${S.playing?'暂停回放':'播放回放'}</span>`;
}
function renderTicks(){
  $('#phaseTicks').innerHTML=PHASES.map((p,i)=>`<button style="left:${p.start/DURATION*100}%" data-phase="${i}" title="${String(i+1).padStart(2,'0')} · ${esc(p.zh)} / ${p.start}s" aria-label="跳转到${esc(p.zh)}阶段"></button>`).join('');
  $('#phaseTicks').querySelectorAll('button').forEach(b=>b.onclick=()=>{S.playing=false;seek(PHASES[Number(b.dataset.phase)].start);logState();});
}

/* ---------- views ---------- */
const VIEW_META={
  graph:{num:'01 /',title:'知识元图谱工作台',sub:'KNOWLEDGE ELEMENT WORKBENCH',desc:'查看知识元、关系与证据来源，沿管线回放结构涌现'},
  elements:{num:'02 /',title:'知识元索引',sub:'KNOWLEDGE ELEMENTS',desc:`按类型检索 ${ELEMENTS.length} 条知识元，核对定义、核验记录与来源编号`},
  sources:{num:'03 /',title:'来源登记',sub:'SOURCES REGISTER',desc:`${SOURCES.length} 条来源的类型、作者年份与可回溯链接`},
  about:{num:'04 /',title:'系统说明',sub:'SYSTEM NOTES',desc:'知识分层、证据纪律与本地协作方式'}
};
function setView(v){
  S.view=v;
  const vm=VIEW_META[v]||VIEW_META.graph;
  $('.section-number').textContent=vm.num;
  $('#pageTitle').textContent=vm.title;
  $('#pageSubtitle').textContent=vm.sub;
  $('#pageDescription').textContent=vm.desc;
  $$('.main-nav a').forEach(a=>a.setAttribute('aria-current',a.dataset.view===v?'page':'false'));
  const graph=v==='graph';
  $('#graphPage').hidden=!graph;$('#elementsPage').hidden=v!=='elements';
  $('#sourcesPage').hidden=v!=='sources';$('#aboutPage').hidden=v!=='about';
  $('#playButton').hidden=!graph;$('#replayButton').hidden=!graph;$('#playbackState').hidden=!graph;
  $('#scopePicker').parentElement.hidden=!graph;$('#moreButton').parentElement.hidden=!graph;
  if(v==='elements')renderElementsPage();if(v==='sources')renderSourcesPage();if(v==='about')renderAboutPage();
  if(graph){requestAnimationFrame(()=>{resize();fitView();});}
}
function renderElementsPage(){
  const q=($('#elementSearch')?.value||'').toLowerCase();
  const tf=$('#elementType')?.value||'';
  const list=ELEMENTS.filter(e=>(e.label+e.id+(e.definition||'')).toLowerCase().includes(q)&&(!tf||e.type===tf));
  $('#elementsPage').innerHTML=`
    <div class="data-toolbar"><div class="data-kicker">KNOWLEDGE ELEMENTS / 知识元索引</div><div class="data-search"><input id="elementSearch" type="search" placeholder="检索知识元 / 定义 / ID" value="${esc($('#elementSearch')?.value||'')}"><select id="elementType" aria-label="按类型筛选"><option value="">全部类型</option>${Object.entries(TYPE_META).map(([k,v])=>`<option value="${k}" ${tf===k?'selected':''}>${esc(v.zh)}（${ELEMENTS.filter(e=>e.type===k).length}）</option>`).join('')}</select></div></div>
    <div class="summary-strip"><div class="summary-item"><span>知识元</span><b>${ELEMENTS.length}</b></div><div class="summary-item"><span>关系</span><b>${RELATIONS.length}</b></div><div class="summary-item"><span>来源</span><b>${SOURCES.length}</b></div></div>
    <div class="table-wrap"><table class="data-table"><thead><tr><th>ID</th><th>知识元</th><th>类型</th><th>定义与著录</th><th>来源</th><th>操作</th></tr></thead><tbody>${list.length?list.map(e=>{
      const tm=TYPE_META[e.type]||{};
      return `<tr><td class="technical">${esc(e.id)}</td><td><b>${esc(e.label)}</b></td><td><span class="category-chip" style="color:${tm.color}">${esc(tm.zh||e.type)}</span></td><td style="white-space:normal;max-width:520px">${esc(e.definition||'')}<small>核验：${esc(e.verification||'未记录')}</small></td><td class="technical">${esc((e.source_ids||[]).join(' · '))}</td><td><button class="table-action" data-locate="${esc(e.id)}">定位 →</button></td></tr>`;
    }).join(''):`<tr><td colspan="6"><div class="empty-state">没有匹配的知识元${tf?`（类型：${esc(TYPE_META[tf]?.zh||tf)}）`:''}。</div></td></tr>`}</tbody></table></div>`;
  $('#elementSearch').oninput=()=>{const v=$('#elementSearch').value;renderElementsPage();$('#elementSearch').focus();$('#elementSearch').setSelectionRange(v.length,v.length);};
  $('#elementType').onchange=()=>renderElementsPage();
  $('#elementsPage').querySelectorAll('[data-locate]').forEach(b=>b.onclick=()=>{setView('graph');requestAnimationFrame(()=>locateNode(b.dataset.locate,true));});
}
function renderSourcesPage(){
  const raw=$('#sourceSearch')?.value||'';
  const q=raw.toLowerCase();
  const list=SOURCES.filter(s=>(s.title+s.id+(s.author||'')).toLowerCase().includes(q));
  $('#sourcesPage').innerHTML=`
    <div class="data-toolbar"><div class="data-kicker">SOURCES / 来源登记</div><div class="data-search"><input id="sourceSearch" type="search" placeholder="检索来源 / 作者 / ID" value="${esc(raw)}"></div></div>
    <div class="summary-strip"><div class="summary-item"><span>来源合计</span><b>${SOURCES.length}</b></div><div class="summary-item"><span>论文</span><b>${SUMMARY.sources_by_type.paper||0}</b></div><div class="summary-item"><span>章节</span><b>${SUMMARY.sources_by_type.chapter||0}</b></div></div>
    <div class="table-wrap"><table class="data-table"><thead><tr><th>ID</th><th>题名</th><th>类型</th><th>作者 / 年份</th><th>链接</th><th>备注</th></tr></thead><tbody>${list.length?list.map(s=>`<tr><td class="technical">${esc(s.id)}</td><td><b>${esc(s.title)}</b></td><td><span class="category-chip">${esc(s.type)}</span></td><td>${esc(s.author||'待补充')}<small>${esc(s.year||'年份待补')}</small></td><td>${(s.library_url||s.url)?`<a class="table-action" href="${esc(s.library_url||s.url)}" target="_blank" rel="noopener">打开 ↗</a>`:'—'}</td><td style="white-space:normal;max-width:400px">${esc(s.note||'')}</td></tr>`).join(''):'<tr><td colspan="6"><div class="empty-state">没有匹配的来源。</div></td></tr>'}</tbody></table></div>`;
  $('#sourceSearch').oninput=()=>{const v=$('#sourceSearch').value;renderSourcesPage();$('#sourceSearch').focus();$('#sourceSearch').setSelectionRange(v.length,v.length);};
}
function renderAboutPage(){
  $('#aboutPage').innerHTML=`
    <div class="data-kicker">SYSTEM / 系统说明</div>
    <h2 style="font-weight:500;font-size:20px;margin:10px 0 18px">MORRIS 知识元工作台</h2>
    <div class="summary-strip"><div class="summary-item"><span>来源</span><b>${SOURCES.length}</b></div><div class="summary-item"><span>知识元</span><b>${ELEMENTS.length}</b></div><div class="summary-item"><span>关系</span><b>${RELATIONS.length}</b></div></div>
    <div style="max-width:820px;line-height:2;color:var(--secondary);font-size:13px">
      <p>工作台读取 Morris 仓库 <code class="mono">data/</code> 下的三张表：来源、知识元、关系。页面为纯静态，数据由构建脚本嵌入，双击即可在浏览器打开，无需联网。</p>
      <p><b style="color:var(--ice)">知识分层</b>：KU → Topic → Theme → Dimension → Domain。层级多对多、可重叠；失去支撑的结构进休眠池，不删除。本工作台的回放只做确定性视图高亮，不自动推理结构。</p>
      <p><b style="color:var(--ice)">证据纪律</b>：来源可回溯、关系无悬挂、状态不手填。点击任一节点可查看定义、核验记录、来源链接与关系证据。</p>
      <p><b style="color:var(--ice)">协作方式</b>：GitHub Desktop 同步仓库；VS Code 中的 Claude 修改 <code class="mono">assets/workbench.js</code> / <code class="mono">assets/workbench.css</code> 后运行 <code class="mono">python scripts/build_workbench.py</code> 重新生成 <code class="mono">workbench.html</code>。</p>
    </div>`;
}

/* ---------- search ---------- */
let searchItems=[],searchIndex=0;
function buildSearchItems(){
  searchItems=[];
  ELEMENTS.forEach(e=>searchItems.push({kind:'知识元',id:e.id,title:e.label,detail:`${e.type} · ${e.scope}`,icon:'node'}));
  RELATIONS.forEach((r,i)=>searchItems.push({kind:'关系',id:r.source,title:`${nodeMap.get(r.source)?.label||r.source} → ${nodeMap.get(r.target)?.label||r.target}`,detail:`${REL_META[r.type]?.zh||r.type} · ${r.evidence||''}`,icon:'link',rel:r.type}));
  SOURCES.forEach(s=>searchItems.push({kind:'来源',id:s.id,title:s.title,detail:`${s.type} · ${s.author||'作者待补'}`,icon:'source'}));
  PHASES.forEach((p,i)=>searchItems.push({kind:'阶段',id:String(i),title:p.zh,detail:p.en,icon:'clock'}));
}
function renderSearch(){
  const q=$('#searchInput').value.trim().toLowerCase();
  const list=searchItems.filter(x=>(x.title+x.detail+x.kind).toLowerCase().includes(q)).slice(0,60);
  if(searchIndex>=list.length)searchIndex=0;
  let last='';
  $('#searchResults').innerHTML=list.length?list.map((x,i)=>{
    const head=x.kind!==last?`<div class="search-group">${esc(x.kind)} / ${esc(x.kind==='知识元'?'ELEMENTS':x.kind==='关系'?'RELATIONS':x.kind==='来源'?'SOURCES':'PHASES')}</div>`:'';last=x.kind;
    return head+`<button class="search-result ${i===searchIndex?'selected':''}" data-i="${i}"><span class="result-icon">${I(x.icon)}</span><span><b>${esc(x.title)}</b><small>${esc(x.detail)}</small></span><em>${esc(x.id)}</em></button>`;
  }).join(''):'<div class="empty-state">未找到匹配项。</div>';
  $('#searchResults').querySelectorAll('[data-i]').forEach(b=>b.onclick=()=>chooseSearch(Number(b.dataset.i)));
}
function chooseSearch(i){
  const x=searchItems.filter(y=>(y.title+y.detail+y.kind).toLowerCase().includes($('#searchInput').value.trim().toLowerCase())).slice(0,60)[i];
  if(!x)return;$('#searchDialog').close();
  if(x.kind==='阶段'){setView('graph');S.playing=false;seek(PHASES[Number(x.id)].start);logState();return;}
  if(x.kind==='关系'){
    setView('graph');setRelFilter(x.rel);requestAnimationFrame(()=>locateNode(x.id,true));return;
  }
  if(x.kind==='来源'){
    const e=ELEMENTS.find(e=>(e.source_ids||[]).includes(x.id));
    setView('graph');if(e)requestAnimationFrame(()=>locateNode(e.id,true));return;
  }
  setView('graph');requestAnimationFrame(()=>locateNode(x.id,true));
}
function openSearch(){buildSearchItems();searchIndex=0;$('#searchInput').value='';renderSearch();$('#searchDialog').showModal();$('#searchInput').focus();}

/* ---------- export ---------- */
function exportView(){
  const data={app:'MORRIS Workbench',exported_at:new Date().toISOString(),view:S.view,time:S.time,phase:PHASES[S.phaseIndex]?.id,
    camera:{...S.cam},filters:{type:S.typeFilter,predicate:S.relFilter,scope:S.scopeFilter},
    selected:[...S.selected],visible_elements:nodes.filter(nodeVisible).map(n=>n.id),visible_relations:links.filter(linkVisible).map(l=>({type:l.type,source:l.source,target:l.target})),
    stats:{sources:SOURCES.length,elements:ELEMENTS.length,relations:RELATIONS.length}};
  const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:'application/json'}));
  const a=document.createElement('a');a.href=url;a.download='morris-workbench-view.json';a.click();URL.revokeObjectURL(url);
  toast('视图已导出为 JSON');
}
let toastTimer=0;
function toast(msg){const t=$('#toast');t.textContent=msg;t.hidden=false;clearTimeout(toastTimer);toastTimer=setTimeout(()=>t.hidden=true,2600);}

/* ---------- pointer interaction ---------- */
const lastPointer={x:0,y:0};
let panning=null,boxSel=null;
stage.addEventListener('pointermove',ev=>{
  const r=stage.getBoundingClientRect();
  lastPointer.x=ev.clientX-r.left;lastPointer.y=ev.clientY-r.top;
  if(S.drag){
    if(S.dragFrom&&Math.hypot(ev.clientX-S.dragFrom.x,ev.clientY-S.dragFrom.y)>4)S.dragMoved=true;
    const p=fromScreen(lastPointer.x,lastPointer.y);S.drag.x=p.x;S.drag.y=p.y;alpha=Math.max(alpha,.35);
  }
  else if(panning){S.userCam=true;S.cam.x=panning.cx+(lastPointer.x-panning.px);S.cam.y=panning.cy+(lastPointer.y-panning.py);stage.classList.add('is-dragging');}
  else if(boxSel){
    const x=Math.min(boxSel.x0,lastPointer.x),y=Math.min(boxSel.y0,lastPointer.y);
    const w=Math.abs(lastPointer.x-boxSel.x0),h=Math.abs(lastPointer.y-boxSel.y0);
    const sr=$('#selectionRect');sr.hidden=false;sr.style.left=x+'px';sr.style.top=y+'px';sr.style.width=w+'px';sr.style.height=h+'px';
  }
});
stage.addEventListener('pointerdown',ev=>{
  if(ev.target===stage||ev.target===base||ev.target===signal||ev.target===world){
    if(ev.shiftKey){boxSel={x0:lastPointer.x,y0:lastPointer.y};stage.classList.add('is-selecting');}
    else panning={px:lastPointer.x,py:lastPointer.y,cx:S.cam.x,cy:S.cam.y};
  }
});
window.addEventListener('pointerup',()=>{
  if(boxSel){
    const a=fromScreen(Math.min(boxSel.x0,lastPointer.x),Math.min(boxSel.y0,lastPointer.y));
    const b=fromScreen(Math.max(boxSel.x0,lastPointer.x),Math.max(boxSel.y0,lastPointer.y));
    S.selected.clear();
    nodes.filter(nodeVisible).forEach(n=>{if(n.x>=a.x&&n.x<=b.x&&n.y>=a.y&&n.y<=b.y)S.selected.add(n.id);});
    updateSelectionInfo();if(S.selected.size)openInspector();
    $('#selectionRect').hidden=true;stage.classList.remove('is-selecting');boxSel=null;
  }
  S.drag=null;S.dragFrom=null;panning=null;stage.classList.remove('is-dragging');
});
stage.addEventListener('wheel',ev=>{
  ev.preventDefault();const r=stage.getBoundingClientRect();
  zoomBy(ev.deltaY>0?.89:1.12,ev.clientX-r.left,ev.clientY-r.top);
},{passive:false});

/* ---------- controls ---------- */
$('#playButton').onclick=togglePlay;$('#replayButton').onclick=replay;
$('#timeline').addEventListener('input',e=>{S.playing=false;seek(Number(e.target.value));logState();});
$('#speedSelect').onchange=e=>S.speed=Number(e.target.value);
$('#zoomIn').onclick=()=>zoomBy(1.16);$('#zoomOut').onclick=()=>zoomBy(.86);
$('#zoomLabel').onclick=fitView;
$('#fitAll').onclick=fitView;$('#fitButton').onclick=()=>{fitView();$('#moreMenu').hidden=true;};
$('#focusSelected').onclick=()=>{const id=[...S.selected][0];if(id)locateNode(id,true);else toast('请先选择节点');};
$('#selectionInfo').onclick=openInspector;
$('#scopePicker').onchange=e=>setScopeFilter(e.target.value);
$('#dockToggle').onclick=()=>{S.dockVisible=!S.dockVisible;$('#graphPage').classList.toggle('dock-hidden',!S.dockVisible);$('#dockToggle').setAttribute('aria-expanded',String(S.dockVisible));requestAnimationFrame(()=>{resize();fitView();});};
$('#toggleDock').onclick=()=>{$('#dockToggle').onclick();$('#moreMenu').hidden=true;};
$('#moreButton').onclick=()=>{const m=$('#moreMenu');m.hidden=!m.hidden;$('#moreButton').setAttribute('aria-expanded',String(!m.hidden));};
$('#exportButton').onclick=()=>{exportView();$('#moreMenu').hidden=true;};
document.addEventListener('click',ev=>{if(!ev.target.closest('.popover-anchor'))$('#moreMenu').hidden=true;});
$('#legendButton').onclick=()=>{const p=$('#legendPanel');p.hidden=!p.hidden;$('#legendButton').setAttribute('aria-expanded',String(!p.hidden));};
$$('.main-nav a').forEach(a=>a.onclick=ev=>{ev.preventDefault();setView(a.dataset.view);});
$('#searchOpen').onclick=openSearch;
$('#helpOpen').onclick=()=>$('#helpDialog').showModal();
$('#footerHelp').onclick=()=>$('#helpDialog').showModal();
$$('.close-dialog').forEach(b=>b.onclick=()=>b.closest('dialog').close());
$$('dialog').forEach(d=>d.addEventListener('click',ev=>{if(ev.target===d)d.close();}));
$('#searchInput').addEventListener('input',()=>{searchIndex=0;renderSearch();});
$('#searchInput').addEventListener('keydown',ev=>{
  const list=searchItems.filter(x=>(x.title+x.detail+x.kind).toLowerCase().includes($('#searchInput').value.trim().toLowerCase())).slice(0,60);
  if(ev.key==='ArrowDown'){ev.preventDefault();searchIndex=clamp(searchIndex+1,0,list.length-1);renderSearch();}
  else if(ev.key==='ArrowUp'){ev.preventDefault();searchIndex=clamp(searchIndex-1,0,list.length-1);renderSearch();}
  else if(ev.key==='Enter'){ev.preventDefault();chooseSearch(searchIndex);}
});
document.addEventListener('keydown',ev=>{
  const typing=/input|textarea|select/i.test(document.activeElement?.tagName||'');
  if((ev.ctrlKey||ev.metaKey)&&ev.key.toLowerCase()==='k'){ev.preventDefault();openSearch();return;}
  if(ev.key==='Escape'){closeInspector();$('#moreMenu').hidden=true;$('#legendPanel').hidden=true;return;}
  if(typing||document.activeElement?.classList.contains('node'))return;
  if(S.view!=='graph')return;
  if(ev.code==='Space'){ev.preventDefault();togglePlay();}
  else if(ev.key.toLowerCase()==='f'){fitView();}
  else if(ev.key==='Enter'&&S.selected.size){locateNode([...S.selected][0],true);}
});

/* ---------- playback loop ---------- */
let lastTs=0;
function clock(ts){
  const dt=Math.min(.1,(ts-lastTs)/1000||0);lastTs=ts;
  if(S.playing&&S.view==='graph'){
    seek(S.time+dt*S.speed);
    if(S.time>=DURATION){S.playing=false;logState();}
  }
  requestAnimationFrame(clock);
}

/* ---------- init ---------- */
buildNodes();buildSidebars();renderTicks();updateMetrics();renderDock();seek(0);logState();renderInspector();updateSelectionInfo();
requestAnimationFrame(()=>{resize();scatter();presettle();fitView();});
[400,1100,2000,3200].forEach(ms=>setTimeout(()=>{if(!S.userCam)fitView();},ms));
requestAnimationFrame(clock);render();
})();
