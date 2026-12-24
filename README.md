# Ice Orbit / Órbita de hielo
A keyboard-only puzzle leaves phone players without a way to move. The second demo adds touch controls and a responsive board. Both versions finish the same route in seven moves with 550 points.

## Play
Extract the entire ZIP. Open antes/index.html or despues/index.html directly in Chromium. Alternatively run this command from the extracted folder with Python 3.

    python3 -m http.server 8000 --bind 127.0.0.1

- Keyboard version at http://127.0.0.1:8000/antes/index.html
- Keyboard and touch version at http://127.0.0.1:8000/despues/index.html

Use the arrow keys to slide until a block or edge stops you. Press R to reset. In the second version you can also tap an arrow or Reiniciar. A blocked move is free. Collect all four stars and stop at the purple portal within ten moves. Each star earns 100 points. A win adds 50 per unused move. The game has one fixed board, Spanish instructions, no sound, no external assets and no saved progress.

## What changed
The folders are Git exports of the repository root from the following commits.

- antes/ b66abdbd292fcc941461361adeb9b5b9fea07995
- despues/ 597dfd2c5153db941bc7c409c90edece4e192ed9

Both use identical rules.js. A native click handler on the new controls sends the same commands as the keyboard. The board scales with the viewport. The three PNGs show the same position after three moves.

## Verification
Run the server above, then in a second terminal in the same directory run the following with Python 3 and Playwright. The test refreshes the screenshots. Set CHROMIUM_BIN to use a specific Chromium executable.

    python3 -m pip install playwright
    python3 -m playwright install chromium
    python3 verify.py

Chromium 156 passed both HTTP and local file runs. Desktop used 1280 × 940 and the touch version also used a 390 × 844 emulated mobile viewport with hasTouch enabled. Each command produced one board update. Right, down, left, up, right, down, right gave 550 points. Ten alternating right and left moves triggered a loss. Reset restored the initial board after each outcome. The test checks position, moves, stars and points along the winning path. No physical handset, Safari or Firefox testing.

## Customer brief
**EN** I adapted a keyboard puzzle for touch screens and verified that the same moves earn the same points on both versions.

**ES** Adapté un juego de teclado a pantallas táctiles y comprobé que la misma ruta da la misma puntuación en ambas versiones.
