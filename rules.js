// Coordinates use row-major cell numbers. A blocked command costs nothing.
const terrain = [
  '....#..',
  '.#.*..#',
  '#....#.',
  '..*..#.',
  '.##....',
  '.*..*#.',
  '...#..O'
].join('');
const directions = {ArrowRight:1, ArrowLeft:-1, ArrowUp:-7, ArrowDown:7};
function start() {
  return {pos:0, moves:0, stars:new Set(), status:'playing'};
}
function slide(state, key) {
  const step = directions[key];
  if (!step || state.status !== 'playing') return;
  const origin = state.pos;
  while (true) {
    const next = state.pos + step;
    if (next < 0 || next >= 49 || terrain[next]==='#') break;
    if (Math.abs(step)===1 && Math.floor(next/7)!==Math.floor(state.pos/7)) break;
    state.pos = next;
    if (terrain[next]==='*') state.stars.add(next);
  }
  if (origin===state.pos) return;
  state.moves++;
  if (state.pos===48 && state.stars.size===4) state.status='won';
  else if (state.moves===10) state.status='lost';
}
function points(state) {
  return state.stars.size*100 + (state.status==='won' ? 50*(10-state.moves) : 0);
}
