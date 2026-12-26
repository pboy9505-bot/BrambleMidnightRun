# Bramble's Midnight Run

A Christmas platformer that runs in any browser, on desktop or phone. Bramble the reindeer runs through twelve levels to relight the village trees and rescue his friend Pip from Old Soot.

## Story

Bramble lights the lamps in Pinefall. His best friend Pip is a candle, so Pip does the big Christmas tree. On Christmas Eve a grumpy lump of coal called Old Soot comes down the hill, takes the presents, takes Pip, and every tree in the valley goes out. There's one of those trees at the end of each level. Light all twelve and go get Pip.

Why Old Soot did it comes out in the scenes between levels.

## The map

Between levels Bramble walks around a map of Pinefall and the hill. The arrow keys, thumb buttons or a tap take him from stop to stop, and Jump goes in. Each tree lights up when you finish its level, Old Soot's footprints show where he went, and the sky gets lighter the further up you are. The card at the top shows which presents and how many secrets you've found there.

## Play

Open `index.html`, or turn on GitHub Pages (Settings, Pages, deploy from `main`, root folder).

| Action | Keyboard | Controller |
| --- | --- | --- |
| Move | Arrows or A D | Stick or D-pad |
| Jump, or fly with Stardust | Space or Z | A |
| Run, and use your suit | X or F (hold to run) | X or B |
| Stomp in the air, enter a chimney | Down or S | Down |
| Pause | P or Esc | Start |

Phones show touch buttons: turn the phone sideways for full screen, and slide your thumb between Run and Jump to press both. Add it to the home screen to play offline. Bounce on a green drum to reach the hill behind the main path. Chimney rooms last 15 seconds: grab every coal for an extra life.

## Santa and his team

Santa waits somewhere in most levels and tosses you a power-up. In Sleigh Chase he flies overhead and drops them. His reindeer join you when you touch them, fly beside you into later levels, and take one hit for you before flying home.

| Reindeer | How they help |
| --- | --- |
| Dasher, Donner | Charge at enemies |
| Comet, Blitzen | Zap enemies with lightning |
| Prancer, Cupid | Gather coal for you |
| Dancer, Vixen | Point out secret areas |

## Secrets

There are 57 hidden areas: cracked floors to stomp through, brick vaults to smash into, sky paths above drums, high ledges, pits worth dropping into and chimney rooms. The stars beside the presents show how many a level has and how many you have found.

## Story scenes

A scene of about 20 seconds plays after each level: Old Soot carrying Pip on, and memories of how Bramble met Pip and what Old Soot used to be. Jump skips it. The Story button on the title screen replays any you have reached.

## Awards and presents

There are 20 awards, listed on the Awards screen. Presents are kept between games, five in each level, and unlock rewards on the Presents screen: Bramble's friends Figgy at 15, Nutmeg at 30 and Tinsel at 45, and at all 60 Butterscotch, Pip as a companion and a secret scene. They all run and jump the same, and what they wear changes colour with the power-up. The story scenes always show Bramble. Pip pulls in coal and takes one hit in each level. A level's stop on the map turns gold when you have all five.

## Power-ups

| Item | What it does |
| --- | --- |
| Cocoa | Makes Bramble big: takes a hit and smashes gingerbread |
| Mittens | Throw snowballs |
| Skates | Dash through enemies and gingerbread, no slipping on ice |
| Ice pick | Cling to walls and wall jump |
| Kite scarf | Double jump, then hold jump to glide |
| Neon candy cane | Ten seconds of neon stripes, extra speed and no damage, with its own music |
| Stardust | Fly for a few seconds |
| Magnet | Pulls coal toward you |

Picking one up shows its name and how to use it. A small bubble over Bramble shows the button. Both go after a second and a half, and the pause screen shows them again.

The four suits also make Bramble big. A hit drops you from suit to big, then from big to small.

## How it is drawn

There are no image files. Every tree, tile and character is drawn as shapes in code at the screen's own resolution, then shaded, outlined and lit. If a device can't keep up, the game quietly draws a bit less finely.

## Files

- `index.html`: the whole game. Levels are in the `LV` array, the longer stretches inside them are in `PART` and `MORE`, and the music is in `SONGS`.
- `sw.js`: offline support on the live site.
- `fonts/`: Lilita One and Nunito, both under the SIL Open Font License.
- `test/route.py`: finds a way through every level with no power-ups at walking speed, then plays it. Run it after changing a level.
- `test/reach.py`: checks that every present and hidden area can be reached.
- `test/traps.py`: looks for places Bramble can get into but not out of.
- `test/drums.py`: bounces on every drum to check that it reaches everything it should, whether or not Jump is held.
- `test/wind.py`: crosses every updraft every sensible way, to check the wind always carries Bramble over.
- `test/map.py`: walks the whole map by keys, taps and thumb buttons.
- `test/story.py`: runs every story scene and earns every award and reward.
- `test/bot.py`: beats both bosses and checks the rules.

## Music

Every level has its own tune and none is used twice. All are traditional or in the public domain, arranged in code.

| Level | Tune |
| --- | --- |
| 1 Lantern Woods | Jingle Bells |
| 2 Skater Pond | Deck the Halls |
| 3 Frostbite Hollow | God Rest Ye Merry Gentlemen |
| 4 Crystal Climb | We Wish You a Merry Christmas |
| 5 Pinetop Climb | O Christmas Tree |
| 6 Blizzard Pass | Carol of the Bells |
| 7 Toyworks | Jolly Old Saint Nicholas |
| 8 Music Box Factory | Dance of the Sugar Plum Fairy |
| 9 Sleigh Chase | Hark! The Herald Angels Sing |
| 10 Aurora Bridge | The First Noel |
| 11 Soot Works | We Three Kings |
| 12 Rooftop Ruckus | Joy to the World |

The story scenes have their own carols, in order: O Come O Come Emmanuel, Away in a Manger, What Child Is This, O Little Town of Bethlehem, In the Bleak Midwinter, Angels We Have Heard on High, Ding Dong Merrily on High, Lo How a Rose, Up on the Housetop, Auld Lang Syne, Once in Royal David's City, and Go Tell It on the Mountain for the secret scene. The map plays O Come, Little Children.


Title: Good King Wenceslas. Intro: Silent Night. Ending: O Come All Ye Faithful. The boss themes, the bonus room tune and the neon candy cane tune are original to this game.
