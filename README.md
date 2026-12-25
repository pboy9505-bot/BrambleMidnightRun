# Bramble's Midnight Run

A Christmas platformer that runs in any browser, on desktop or phone. Bramble the reindeer runs through five levels to win back the village presents from Old Soot.

## Play

Open `index.html`, or turn on GitHub Pages (Settings, Pages, deploy from `main`, root folder).

| Action | Keyboard | Controller |
| --- | --- | --- |
| Move | Arrows or A D | Stick or D-pad |
| Jump, or fly with Stardust | Space or Z | A |
| Run and throw | X or F (hold to run) | X or B |
| Stomp in the air, enter a chimney | Down or S | Down |
| Pause | P or Esc | Start |

Phones show touch buttons: turn the phone sideways for full screen, and slide your thumb between Run and Jump to press both. Add it to the home screen to play offline. Bounce on a green drum to reach the hill behind the main path. Chimney rooms last 15 seconds: grab every coal for an extra life.

## Files

- `index.html`: the whole game. Levels are in the `LV` array and the music is in `SONGS`.
- `sw.js`: offline support on the live site.
- `fonts/`: Press Start 2P and Nunito, both under the SIL Open Font License.
- `test/bot.py`: a Playwright bot that plays every level to the end. Run it after changing a level.

## Music

Traditional carols, arranged in code: Jingle Bells, God Rest Ye Merry Gentlemen, Deck the Halls, O Christmas Tree, We Wish You a Merry Christmas.
