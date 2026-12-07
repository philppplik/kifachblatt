(() => {
  const box=document.querySelector('.kfb-focus'), input=document.getElementById('sq');
  if(!box||!input)return;
  const track=box.querySelector('.kfb-focus-track'), controls=box.querySelector('.kfb-focus-controls');
  const toggle=box.querySelector('[data-focus-toggle]');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  let paused=reduced.matches;
  controls.hidden=false;
  function paint() {
    toggle.textContent=paused?'Rotation starten':'Rotation pausieren';
  }
  function showWhenEmpty() { box.hidden=Boolean(input.value.trim()); }
  function move(direction,animate=true) {
    if(box.hidden)return;
    const items=[...track.children];
    if(items.length<2)return;
    const max=Math.max(0,track.scrollWidth-track.clientWidth);
    const step=items[1].offsetLeft-items[0].offsetLeft;
    if(max<2||step<1)return;
    const x=track.scrollLeft;
    const next=direction>0?(x>max-3?0:Math.min(max,x+step)):(x<3?max:Math.max(0,x-step));
    track.scrollTo({left:next,behavior:animate&&!reduced.matches?'smooth':'instant'});
  }
  function pause() {paused=true;paint();}
  toggle.addEventListener('click',()=>{paused=!paused;paint();});
  box.querySelector('[data-focus-prev]').addEventListener('click',()=>move(-1));
  box.querySelector('[data-focus-next]').addEventListener('click',()=>move(1));
  track.addEventListener('pointerdown',e=>{if(e.pointerType==='touch'||e.pointerType==='pen')pause();},{passive:true});
  track.addEventListener('keydown',e=>{
    if(e.target===track&&(e.key==='ArrowLeft'||e.key==='ArrowRight')){
      e.preventDefault();move(e.key==='ArrowRight'?1:-1);
    }
  });
  input.addEventListener('input',showWhenEmpty);
  input.closest('form')?.addEventListener('submit',showWhenEmpty);
  input.addEventListener('search',showWhenEmpty);
  window.addEventListener('pageshow',showWhenEmpty);
  reduced.addEventListener?.('change',()=>{if(reduced.matches)pause();});
  let visible=true;
  if('IntersectionObserver' in window)new IntersectionObserver(items=>{
    visible=items.some(item=>item.isIntersecting);
  },{threshold:0.1}).observe(box);
  window.setInterval(()=>{
    if(!paused&&visible&&!document.hidden&&!box.hidden&&!box.matches(':hover')&&!box.contains(document.activeElement))move(1);
  },7000);
  paint(); showWhenEmpty();
})();