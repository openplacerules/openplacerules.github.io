// Interactive map and directory, restored from the original homepage.
(function () {
'use strict';
const RANK={allowed:1,restricted:2,prohibited:3};
const LABEL={camera_glasses:'Camera glasses',recording:'Recording',ai_capture:'AI capture',robots:'Robots',drones:'Drones',ai_agents:'AI agents'};
const strictest=r=>Object.values(r).sort((a,b)=>RANK[b]-RANK[a])[0]||'unknown';
const theme=getComputedStyle(document.documentElement);
const token=n=>theme.getPropertyValue(n).trim();
const mapColors=Object.fromEntries(['prohibited','restricted','allowed','unknown'].map(k=>[k,token('--opr-map-'+k)]));
const markerRing=token('--opr-surface');
const color=v=>mapColors[v]||mapColors.unknown;
const esc=s=>String(s??'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
// Phones: one finger scrolls the page, two fingers move and pinch the map (cooperative gestures).
// Stacked layout: scroll-wheel zoom only after the map is clicked, so the page scroll never gets stuck.
const COARSE=matchMedia('(pointer: coarse)').matches, STACKED=()=>matchMedia('(max-width: 800px)').matches;
const map=L.map('map',{worldCopyJump:true,dragging:!COARSE,tap:false,scrollWheelZoom:false,wheelPxPerZoomLevel:120,minZoom:1}).setView([30,0],STACKED()?1:2);
// wide layout: centre the world in the part of the map not covered by the floating directory panel
if(!STACKED())map.panBy([(document.getElementById('directory').offsetWidth+14)/2,0],{animate:false});
{const hint=document.getElementById('hint'),mc=document.getElementById('map');let ht;
 const flash=()=>{hint.classList.add('on');clearTimeout(ht);ht=setTimeout(()=>hint.classList.remove('on'),1100);};
 if(COARSE){let sy=null;
  mc.addEventListener('touchstart',e=>{sy=e.touches.length===1?e.touches[0].clientY:null;hint.classList.remove('on');},{passive:true});
  mc.addEventListener('touchmove',e=>{if(sy!=null&&e.touches.length===1&&Math.abs(e.touches[0].clientY-sy)>12){flash();sy=null;}},{passive:true});}
 map.on('click focus',()=>map.scrollWheelZoom.enable());
 mc.addEventListener('mouseleave',()=>map.scrollWheelZoom.disable());
 matchMedia('(max-width: 800px)').addEventListener('change',e=>{map.scrollWheelZoom.disable();map.invalidateSize();});
 if(STACKED())document.getElementById('legend').open=false;
 document.querySelector('.jump').addEventListener('click',e=>{e.preventDefault();document.getElementById('directory').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});});}
const hv=location.hash.slice(1).split(',').map(Number);if(hv.length===3&&hv.every(Number.isFinite)){map.setView([hv[0],hv[1]],hv[2]);requestAnimationFrame(()=>document.getElementById('map-section').scrollIntoView({block:'start',behavior:'instant'}));}
window.addEventListener('hashchange',()=>{const h=location.hash.slice(1).split(',');if(h.length===3&&h.every(x=>x.trim()!==''&&Number.isFinite(Number(x)))){map.setView([Number(h[0]),Number(h[1])],Number(h[2]));document.getElementById('map-section').scrollIntoView({block:'start',behavior:'instant'});}});
if(/bounds/.test(location.search))setTimeout(()=>{document.getElementById('bounds').checked=true;showBounds=true;render()},0);
// Soft, muted basemap: standard OpenStreetMap tiles (free, no key), calmed with a CSS filter
// (img.leaflet-tile). keepBuffer keeps nearby tiles loaded so panning shows no blank edges.
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,keepBuffer:6,updateWhenZooming:false,attribution:'© <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'}).addTo(map);
let showBounds=false,all=[],layer=L.layerGroup().addTo(map),markers={};
const TODAY=new Date().toISOString().slice(0,10);
function fillStats(){const v={entries:all.length,jurisdictions:new Set(all.map(e=>e.country)).size,owner_verified:all.filter(e=>PlaceRulesCore.isOwner(e)).length};document.querySelectorAll('[data-stat]').forEach(el=>{const k=el.getAttribute('data-stat');if(k in v&&!el.textContent.trim())el.textContent=v[k];});}
function badges(e){const st=PlaceRulesCore.lifecycle(e,TODAY);let b='';if(PlaceRulesCore.isOwner(e))b+='<span class="badge owner">owner-verified</span>';if(st==='expired')b+=`<span class="badge warn">expired ${esc(e.expires)}</span>`;else if(st==='not_yet_in_force')b+=`<span class="badge warn">from ${esc(e.effective_from||'TBC')}</span>`;else if(st==='proposed')b+='<span class="badge warn">proposed, not in force</span>';else if(st==='temporary')b+='<span class="badge warn">temporary</span>';if(PlaceRulesCore.isOwnSites(e))b+=`<span class="badge">own sites only${PlaceRulesCore.sitesOf(e).length?' · '+PlaceRulesCore.sitesOf(e).length+' listed':''}</span>`;else if(st==='stale')b+='<span class="badge warn">owner file unreachable</span>';if(e.expires&&st!=='expired')b+=`<span class="badge">until ${esc(e.expires)}</span>`;if(e.geometry)b+=`<span class="badge">${e.geometry.type==='circle'?'radius '+Math.round(e.geometry.radius_m/100)/10+' km':'boundary'}</span>`;return b}
function displayVal(v){const b=String(v||'').trim().split(/\s/)[0];return {allowed:'source: permitted',restricted:'source: restricted',prohibited:'source: not permitted'}[b]||v}
function sourceStates(k,v){const label=k==='recording'?'photography':(LABEL[k]||k);const raw=String(v||'').trim();const m=raw.match(/^(allowed|restricted|prohibited)\b(.*)$/i);if(!m)return 'Source states: '+raw;const be=/^(smart glasses|robots|drones|AI agents)$/.test(label)?'are':'is';const head={allowed:'Source states '+label+' '+be+' permitted',restricted:'Source states '+label+' '+be+' restricted',prohibited:'Source states '+label+' '+be+' not permitted'}[m[1].toLowerCase()];const rest=m[2].trim();return rest?head+' '+rest:head}
function pills(r){return Object.entries(r).map(([k,v])=>`<span class="pill ${String(v).split(/\s/)[0]}">${LABEL[k]}: ${displayVal(v)}</span>`).join('')}
function popupCheck(e){if(window.OpenPlaceRulesQuickCheck)return OpenPlaceRulesQuickCheck.html(e,false,false);var q=String.fromCharCode(34);return '<span hidden data-opr-entry='+q+esc(e.id)+q+'></span>';}
function popup(e){return `<b>${esc(e.name)}</b>${badges(e)}<br>${pills(e.rules)}<br>${esc(e.summary)}`+
 (e.zones.length?`<br><i>Zones:</i> ${e.zones.map(z=>esc(z.zone)+' → '+esc(Object.entries(z).filter(([k])=>k!=='zone').map(([k,v])=>sourceStates(k,v)).join('; '))).join('; ')}`:'')+
 `${popupCheck(e)}<br><small>${esc(e.effective_or_reported_date||'')} · ${esc(e.status)} · <a href="${esc(e.source.url)}" target="_blank" rel="noopener">source (${esc(e.source.publisher)})</a> · ${esc(e.verification)}</small>`}
let selectedMapId=null;
function selectForHero(e){
 selectedMapId=e.id;
 document.querySelectorAll('#list .item.selected').forEach(el=>el.classList.remove('selected'));
 for(const el of document.getElementById('list').children)if(el.dataset.id===e.id){el.classList.add('selected');break;}
 document.dispatchEvent(new CustomEvent('opr:select-place',{detail:{id:e.id,activity:document.getElementById('act').value}}));
}
map.on('popupopen',ev=>{
 const pop=ev.popup, el=pop.getElement();
 if(!el)return;
 const content=el.querySelector('.leaflet-popup-content');
 const selected=all.find(x=>x.id===selectedMapId);
 if(content&&selected&&!content.querySelector('.popup-hero')){
   const row=document.createElement('div');row.className='popup-hero';
   const a=document.createElement('a');a.href='#lookup';a.textContent='Show in the lookup above';
   a.addEventListener('click',e=>{e.preventDefault();selectForHero(selected);document.querySelector('.hud-shell').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});});
   const b=document.createElement('a');b.href='p/'+encodeURIComponent(selected.id)+'/';b.textContent='Full place page';
   row.append(a,document.createTextNode(' · '),b);content.appendChild(row);pop.update();
 }
 if(STACKED())return;
 requestAnimationFrame(()=>{
  const p=el.getBoundingClientRect(),d=document.getElementById('directory').getBoundingClientRect();
  if(p.right>d.left-12&&p.left<d.right&&p.bottom>d.top&&p.top<d.bottom)map.panBy([p.right-d.left+12,0]);
 });
});

function render(){
 const q=document.getElementById('q').value, act=document.getElementById('act').value, val=document.getElementById('val').value;
 document.getElementById('actLbl').textContent=act?LABEL[act].toLowerCase():'record';
 const terms=q.toLowerCase().split(/\s+/).filter(Boolean);
 const rows=all.filter(e=>{const h=[e.name,e.summary,e.kind,e.country,e.region,e.source.publisher].join(' ').toLowerCase();
  if(!terms.every(t=>h.includes(t)))return false; if(act&&!e.rules[act])return false;
  if(val&&(act?e.rules[act]!==val:!Object.values(e.rules).includes(val)))return false; return true;});
 layer.clearLayers(); markers={};
 const seen={};
 rows.forEach(e=>{const L0=e.location; if(L0.lat==null)return;
  const key=L0.lat+','+L0.lng; const n=seen[key]=(seen[key]||0)+1; // fan out entries sharing a point
  const lat=L0.lat+(n-1)*0.02*Math.cos(n), lng=L0.lng+(n-1)*0.02*Math.sin(n);
  const v=act?e.rules[act]:strictest(e.rules);
  const own=PlaceRulesCore.isOwnSites(e),sites=PlaceRulesCore.sitesOf(e),op=e.status==='proposed'?.35:.9;
  // Chains and operators: a filled dot at each listed site; at the representative point only a hollow ring, so a chain never paints an area.
  // A site with an outline (e.g. a named park) is matched by containment, so its outline is drawn too.
  sites.forEach(s=>{if(s.geometry)L.geoJSON(s.geometry,{style:{color:color(v),weight:1.5,fillOpacity:.1},interactive:false}).addTo(layer);});
  const sm=sites.map(s=>L.circleMarker([s.lat,s.lng],{radius:5.5,color:markerRing,weight:1.5,fillColor:color(v),fillOpacity:op}).bindPopup(popup(e)+`<br><small>Site: ${esc(s.name)}</small>`).addTo(layer));
  if(sm.length){sm.forEach(s=>s.on('click',()=>selectForHero(e)));markers[e.id]=sm[0];return;} // listed sites replace the representative point
  const m=own?L.circleMarker([lat,lng],{radius:5.5,color:color(v),weight:1.5,fillColor:markerRing,fillOpacity:.6,dashArray:'2'}).bindPopup(popup(e))
   :L.circleMarker([lat,lng],{radius:e.scope==='venue'||e.scope==='zones'||e.scope==='radius'?6:4.5,color:markerRing,weight:1.5,fillColor:color(v),fillOpacity:op,dashArray:e.location.precision==='representative_point'?'2':null}).bindPopup(popup(e));
  const g=e.geometry;
  if(g&&g.type==='circle') L.circle(g.center,{radius:g.radius_m,color:color(v),weight:1,fillOpacity:.08}).addTo(layer);
  else if(g&&showBounds) L.geoJSON(g,{style:{color:color(v),weight:1,fillOpacity:.04},interactive:false}).addTo(layer);
  m.on('click',()=>selectForHero(e));m.addTo(layer); markers[e.id]=m;});
 document.getElementById('count').textContent=`${rows.length} of ${all.length} entries · ${rows.filter(e=>e.location.lat==null).length} shown in list only (organization/nationwide)`;
 document.getElementById('list').innerHTML=rows.map(e=>`<div class="item${e.id===selectedMapId?' selected':''}" data-id="${e.id}"><h3 tabindex="0">${esc(e.name)}${badges(e)}</h3>${pills(e.rules)}<div class="meta">${esc(e.country)}${e.region?' · '+esc(e.region):''} · ${esc(e.scope)} · ${esc(e.effective_or_reported_date||'n.d.')}${e.status!=='in_force'?' · '+esc(e.status):''}</div><div class="meta">${esc(e.summary)}</div><div class="meta"><a href="${esc(e.source.url)}" target="_blank" rel="noopener">${esc(e.source.publisher)}</a> (${e.source.type}) · ${esc(e.verification)}</div></div>`).join('');
}
function openListItem(it){
 const e=all.find(x=>x.id===it.dataset.id);if(e)selectForHero(e);
 const m=markers[it.dataset.id];
 if(m){map.setView(m.getLatLng(),9);if(!STACKED())map.panBy([(document.getElementById('directory').offsetWidth+14)/2,0],{animate:false});m.openPopup();
  if(STACKED())document.getElementById('map').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'});}
}
document.getElementById('list').addEventListener('click',ev=>{if(ev.target.closest('a,button,.opr-check'))return;const it=ev.target.closest('.item');if(it)openListItem(it);});
document.getElementById('list').addEventListener('keydown',ev=>{if((ev.key==='Enter'||ev.key===' ')&&ev.target.matches('.item h3')){ev.preventDefault();openListItem(ev.target.closest('.item'));}});
['q','act','val'].forEach(id=>document.getElementById(id).addEventListener('input',render));
document.getElementById('bounds').addEventListener('change',ev=>{showBounds=ev.target.checked;render();});
map.on('click',async ev=>{const act=document.getElementById('act').value||'recording';
 const r=STATIC?PlaceRulesCore.check(all,{lat:ev.latlng.lat,lng:((ev.latlng.lng+540)%360)-180,activity:act}):await (await fetch(`api/check?lat=${ev.latlng.lat}&lng=${((ev.latlng.lng+540)%360)-180}&activity=${act}`)).json();
 const o=document.getElementById('checkOut');o.setAttribute('role','status');o.style.display='block';
 o.innerHTML=`<span class="pill ${r.answer}">${LABEL[act]}: ${({allowed:"source: permitted",restricted:"source: restricted",prohibited:"source: not permitted"})[r.answer]||r.answer}</span> ${esc(r.explanation)}<br><small>Confidence: ${esc(r.confidence)}</small>${(r.chains_and_operators||[]).length?`<br><small>${r.chains_and_operators.length} chain/operator rule(s) nearby apply only at their own sites: ${r.chains_and_operators.slice(0,4).map(c=>esc(c.name)+(typeof c.distance_m==='number'?' ('+esc(c.distance_m)+' m)':'')).join(', ')}${r.chains_and_operators.length>4?'…':''}</small>`:''}<br><small>${esc(r.disclaimer||'')} <a href="terms.html">Terms</a></small>`;});
const STATIC=true;
window.OpenPlaceRulesSeed().then(d=>{all=d.entries;fillStats();render();if(window.__tryPending){const p=window.__tryPending;window.__tryPending=null;window.tryCheck(...p)}});

// Try a coordinate: same check() and same seed data the map uses, so no extra requests.
(function(){
 const out=document.getElementById('tryOut'), form=document.getElementById('tryForm');
 const SHOWN={allowed:'source: permitted',restricted:'source: restricted',prohibited:'source: not permitted',unknown:'no rule found'};
 const ORIGIN='https://openplacerules.org';
 function clip(s,n){s=String(s||'');return s.length>n?s.slice(0,n-1).replace(/\s+\S*$/,'')+'...':s}
 function copy(text,btn){const done=()=>{const o=btn.textContent;btn.textContent='Copied';setTimeout(()=>btn.textContent=o,1400)};
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(text).then(done,()=>fallback(text,done));else fallback(text,done)}
 function fallback(text,done){const ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done()}catch(e){}ta.remove()}
 let copies={};
 window.tryCheck=function(lat,lng,act){
  if(!all.length){out.style.display='block';out.textContent='Loading the registry...';window.__tryPending=[lat,lng,act];return}
  const r=PlaceRulesCore.check(all,{lat,lng,activity:act});
  const ms=(r.matches||[]).filter(m=>m.source);
  const list=ms.slice(0,3).map(m=>'<li><a href="p/'+encodeURIComponent(m.id)+'/">'+esc(m.name)+'</a>'+(m.site?' (at '+esc(m.site)+')':'')+': <a href="'+esc(m.source)+'" target="_blank" rel="noopener">official source</a></li>').join('');
  const share=ORIGIN+'/check.html?lat='+lat+'&lng='+lng+'&a='+act;
  const curl='curl https://openplacerules.org/api/v1/near/'+Math.floor(lat)+'/'+Math.floor(lng)+'.json';
  const mcp='check_place_rules {"lat": '+lat+', "lng": '+lng+', "activity": "'+act+'"}';
  copies={share,curl,mcp};
  out.style.display='block';
  out.innerHTML='<span class="pill '+esc(r.answer)+'">'+esc(LABEL[act])+': '+esc(SHOWN[r.answer]||r.answer)+'</span> <small>'+lat+', '+lng+' \u00b7 confidence: '+esc(r.confidence)+'</small><div>'+esc(clip(r.explanation,420))+'</div>'+
   (list?'<ul class="srcs">'+list+'</ul>':'<div><small>No sourced rule found for this spot and activity. Unknown does not mean allowed.</small></div>')+
   '<div class="copyrow"><span>Copy:</span><button type="button" data-copy="share">Share link</button><button type="button" data-copy="curl">curl command</button><button type="button" data-copy="mcp">MCP call</button></div>'+
   '<small>'+esc(r.disclaimer||'Unknown does not mean allowed.')+'</small>';
 };
 out.addEventListener('click',ev=>{const b=ev.target.closest('button[data-copy]');if(b)copy(copies[b.dataset.copy],b)});
 form.addEventListener('submit',ev=>{ev.preventDefault();const lat=parseFloat(document.getElementById('tryLat').value),lng=parseFloat(document.getElementById('tryLng').value);if(!Number.isFinite(lat)||!Number.isFinite(lng))return;window.tryCheck(+lat.toFixed(5),+lng.toFixed(5),document.getElementById('tryAct').value||'recording')});
 document.querySelectorAll('.try .presets button').forEach(b=>b.addEventListener('click',()=>{document.getElementById('tryLat').value=b.dataset.lat;document.getElementById('tryLng').value=b.dataset.lng;window.tryCheck(+b.dataset.lat,+b.dataset.lng,document.getElementById('tryAct').value||'recording')}));
})();
})();
