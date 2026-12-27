# Ice Orbit / Órbita de hielo

A keyboard puzzle needed controls that worked on a phone. This demo adds a responsive board and touch buttons while keeping the original movement and scoring rules. The same seven moves earn **550 points** with either input.

[Keyboard version](screenshots/antes-1280.png) · [Desktop](screenshots/despues-1280.png) · [Mobile preview](screenshots/despues-390.png)

![The ship after three moves, with two stars collected](screenshots/despues-1280.png)

## Play locally

Open [index.html](index.html) in a browser after downloading the files. No build, account or external assets are required. To serve the game locally, run the following from the repository root and open http://127.0.0.1:8000/.

    python -m http.server 8000 --bind 127.0.0.1

Use the arrow keys or tap an arrow. The ship slides until it reaches an obstacle or the edge. Collect all four stars and stop on the purple portal within ten moves. A blocked move is free. Each star gives 100 points. A win adds 50 points for each unused move. Press R or tap Reiniciar to reset.

The interface is in Spanish. There is one board, no audio and no persistent save.

## Compare the revisions

Use a full Git clone for the historical comparison. These commands show the change and open the keyboard version in a separate directory without switching the current branch.

    git log --oneline --reverse
    git diff b66abdb 597dfd2 -- index.html orbit.css play.js rules.js
    git worktree add --detach ../ice-orbit-keyboard b66abdb

Open the index.html in that directory. The newer version adds five native buttons and responsive styling. The buttons send one command per activation through the same path as the keyboard. [The rules](rules.js) are unchanged.

## Run the browser tests

Use Python 3.10 or later. On Windows, substitute py for python if needed.

    python -m pip install playwright
    python -m playwright install chromium
    python verify.py

[The test](verify.py) serves temporary game files on loopback, then repeats the checks using local files. It also reads the first revision when run in a full clone. The source ZIP runs the current version only. Set CHROMIUM_BIN to select a local Chromium executable.

Chromium 156 passed desktop keyboard tests at 1280 × 940 and emulated touch tests at 390 × 844. The route right, down, left, up, right, down, right collected four stars and scored 550. The checks include one board update per command, blocked movement, loss after ten alternating moves and reset after either outcome. Physical phones, Safari and Firefox remain untested.

## Optional GitHub Pages deployment

Keep the repository private unless you intend to share it. A Pages site can expose the game publicly even when the repository is private. Check site visibility and plan availability before enabling Pages. If publication is intended and available, select Settings, Pages, Deploy from a branch, main and / (root). Save and use the site URL shown by GitHub. All game assets use relative paths.

## Project summary

**EN** I added touch controls to a keyboard puzzle and verified that the same moves produce the same scores.

**ES** Adapté un juego de teclado a pantallas táctiles y comprobé que la misma ruta da la misma puntuación.
