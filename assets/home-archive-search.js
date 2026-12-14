/* Homepage filters search the full editorial archive, not only page one. */
(() => {
  const controls=document.querySelector('#home-filter');
  if(!controls || !window.fetch) return;
  const input=controls.querySelector('input'), topic=controls.querySelector('select');
  const status=document.querySelector('#archive-count'), target=document.querySelector('#archive-cards');
  const pager=document.querySelector('.hp-pager'), cover=document.querySelector('#home-cover');
  const empty=document.querySelector('#archive-empty'), title=document.querySelector('#home-list-title');
  const initial=[...target.children];
  let index, seq=0;
  const getIndex=()=>index ||= fetch('/thema/archiv/index.json',{cache:'no-cache'})
    .then(r=>{if(!r.ok) throw new Error('archive index unavailable'); return r.json();})
    .catch(err=>{index=null;throw err;});
  function reset(){
    if(cover) cover.classList.remove('hc-filtered');
    if(pager) pager.hidden=false;
    empty.hidden=true;title.textContent='Weitere Analysen';status.textContent='';target.replaceChildren(...initial);
  }
  function elem(tag, cls, text){
    const node=document.createElement(tag);
    if(cls) node.className=cls;
    if(text) node.textContent=text;
    return node;
  }
  function card(a){
    const row=elem('article','hc-card');
    const link=elem('a','hc-media');
    const href='/'+encodeURIComponent(a.slug);
    link.href=href;link.tabIndex=-1;link.setAttribute('aria-hidden','true');
    if(/^\/assets\/[a-zA-Z0-9/_-]+\.(?:jpg|png|webp)$/.test(a.image)){
      const img=elem('img');img.src=a.image;img.alt=a.alt||'';img.width=800;img.height=450;
      img.loading='lazy';img.decoding='async';link.append(img);
    }else{
      const abstract=elem('div','hc-abstract');abstract.append(elem('span','',a.topic),elem('b','',a.initial||'KI'));link.append(abstract);
    }
    const copy=elem('div','hc-copy'), meta=elem('div','hc-meta');
    meta.append(elem('span','',a.topic),elem('span','',a.date));
    const headline=elem('h3'), textlink=elem('a','',a.title);textlink.href=href;headline.append(textlink);
    copy.append(meta,headline);row.append(link,copy);return row;
  }
  async function update(){
    const now=++seq, q=input.value.trim().toLocaleLowerCase('de'), t=topic.value;
    if(!q&&!t){reset();return;}
    status.textContent='Suche läuft …';
    let items;
    try{items=await getIndex();}catch(_){if(now===seq){reset();status.textContent='Suche hier gerade nicht verfügbar. Nutze die Volltextsuche.';}return;}
    if(now!==seq)return;
    const found=items.filter(x=>(!t||x.topic===t)&&(!q||[x.title,x.dek,x.topic,x.date].join(' ').toLocaleLowerCase('de').includes(q)));
    target.replaceChildren(...found.map(card));
    if(cover) cover.classList.add('hc-filtered');
    if(pager) pager.hidden=true;
    title.textContent='Suchergebnisse';empty.hidden=found.length!==0;
    status.textContent=found.length===1?'1 Beitrag':`${found.length} Beiträge`;
  }
  input.addEventListener('input',update);topic.addEventListener('change',update);
  controls.hidden=false;
  if(input.value||topic.value)update();
})();
