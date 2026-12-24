const $ = selector => document.querySelector(selector);
let state=start();
const ship='<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#ff8b60" d="M18 30L24 47L30 30Z"/><path fill="#54d7fe" d="M15 20L5 39L24 32L43 39L33 20Z"/><path fill="#fff" d="M24 2Q11 13 16 33H32Q37 13 24 2"/><circle cx="24" cy="20" r="6" fill="#173562" stroke="#83efff" stroke-width="2"/></svg>';
function render() {
  $('#map').innerHTML=Array.from(terrain,(tile,i)=>{
    const kind=tile==='#'?'ice':tile==='O'?'gate':tile==='*'&&!state.stars.has(i)?'star':'';
    return '<div class="'+kind+'">'+(state.pos===i?ship:'')+'</div>';
  }).join('');
  $('#map').setAttribute('aria-label','Nave en fila '+(1+Math.floor(state.pos/7))+', columna '+(1+state.pos%7));
  $('#stars').textContent=state.stars.size+' / 4';
  $('#moves').textContent=state.moves+' / 10';
  $('#score').textContent=points(state);
  $('output').textContent=state.status==='won'?'¡Misión completa!':state.status==='lost'?'Sin impulsos. Reinicia para volver a jugar.':
    state.stars.size===4?'¡Al portal violeta!':'Cada estrella suma 100 puntos';
}
function command(key) {
  if (key==='r') state=start();
  else slide(state,key);
  render();
}
document.addEventListener('keydown',event=>{
  if (event.ctrlKey || event.metaKey || event.altKey || event.repeat) return;
  const key=event.key==='R'?'r':event.key;
  if (key==='r' || Object.hasOwn(directions,key)) {
    event.preventDefault();
    command(key);
  }
});
render();
// Native button activation unifies touch, mouse and focused keyboard input.
$('nav').addEventListener('click',event=>{
  const button=event.target.closest('button');
  if (button) command(button.dataset.key);
});
