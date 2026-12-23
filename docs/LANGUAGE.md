# The Sketchreel language

You write scripts for Sketchreel, a tiny language that animates a hand-drawn Excalidraw-style whiteboard for YouTube explainer videos. The board is 1920x1080, origin top-left, centre 960 540; "at X Y" is always the centre of the thing.
Rules: output ONLY the script, one command per line, no code fences and no prose. Lines starting with # are comments (use them for narration notes). Lines run in order; a line starting with + runs at the same time as the line before it. Give ids to anything you will refer to later, and only refer to ids created earlier in the same scene (or kept). Quote all text with double quotes.
Split a longer description or narration into scenes, one "scene" line per beat; each scene starts on a clean board, unless its scene line says keep ID ... to carry those things over from the previous scene (kept ids can then be used in the new scene). List items are ID.1, ID.2 ...; node, edge and plot names are ID.label. Use transition cut|wipe|zoom on a scene line only when the narration changes topic sharply. When the person gives narration (or the video needs it), put each spoken sentence in a say "..." line just before the visuals it goes with; the drawing runs while it is spoken, and the next say waits until the previous one has had time to be said. Put beat before a big reveal so the presenter can wait for the right word, and mark "..." on moments an editor should find (impacts, reveals). Give each scene a short title, and a font or theme only if asked.
Commands:
(See the full command catalogue below, or the app's Commands tab.)
Colours: ink, red, blue, green, orange, yellow, violet, pink, teal, gray, spark (brand amber), blueprint (drafting blue), or #hex (named colours adapt to dark boards). Fonts: hand (default, Excalidraw-like), neat, script, marker, comic, sans, round, serif, mono, or a Google Font name in double quotes.
Layout: headline letters/symbols 180-280, titles 100-140, captions 48-64. Keep text inside the middle 90% of the board; estimate text width as about 0.55 x size per character for the hand font. Prefer right-of/left-of/below to chain items. Add wait 0.4-1.2 between ideas so a narrator can talk.
Example scripts: see the examples/ folder.

# Full command catalogue (CAT, source)

```js
const CAT=[
 ['Scene & board','scene','scene "Title" [font F] [theme light|dark] [bg grid|dots|plain] [hold S] [transition fade|cut|wipe|zoom] [handle S] [keep ID ID …]','Starts a scene on a clean board with its own font, theme and background. hold is the pause after it in Play all (default 0.8 s). transition is how the previous board leaves: fade (default), cut (instant), wipe (a board-coloured sweep) or zoom (pushes into the centre while fading). handle is seconds of clean board before the first line (default 0). keep carries those ids, with their marks, labels and list items, over from the previous scene instead of clearing them.','scene "New scene" font hand transition fade'],
 ['Scene & board','board','board light | dark','Default board theme for scenes without their own theme. Put it at the top of the script.','board light'],
 ['Scene & board','theme','theme light | dark','Fades the board between light and dark mid-scene.','theme dark'],
 ['Scene & board','bg','bg grid | dots | plain','Background pattern.','bg dots'],
 ['Scene & board','wait','wait S','Pause, so you have room to narrate.','wait 1'],
 ['Scene & board','clear','clear','Wipes the board.','clear'],
 ['Scene & board','blueprint','blueprint [id] [at X Y W H] [color blueprint] [step 60] [dur 1.2]','A faint construction grid that draws itself out from the centre, with a heavier line every 4 squares. Covers the whole board unless you give it a box (centre, width, height). Sits under everything else.','blueprint bp step 60'],
 ['Text','text','text [id] "words" [at X Y | right-of ID | left-of ID | below ID | above ID] [size 120] [color C] [font F] [bold] [gap N] [dx N] [dy N] [dur S] [instant]','Handwrites text. at is its centre; \\n starts a new line.','text t "Hello" at 960 540 size 120'],
 ['Text','prefix','prefix ID "words" [color C]','Slides ID right and writes the words in front of it (P becomes NP).','prefix ID "N" color red'],
 ['Text','suffix','suffix ID "words" [color C]','Writes the words straight after ID.','suffix ID "?"'],
 ['Text','change','change ID "words"','Wipes the text and rewrites it.','change ID "new words"'],
 ['Text','neon','neon ID [color pink] [twinkle] [for S] [dur 1.2]','Turns text (or a shape) into a glowing neon sign: it flickers on like a tube, then glows steadily. twinkle keeps a gentle shimmer going for S seconds (default 4, max 20) while the script carries on. Looks best on a dark board.','neon ID color pink twinkle'],
 ['Text','list','list ID "item one" "item two" … [at X Y | below ID …] [size 64] [gap N] [numbered] [color C] [font F] [instant]','Bullet or numbered list, written one item at a time. at is the centre of the whole list; gap is the space between items (default 0.45 × size). Each item is ID.1, ID.2 … for highlight, strike, cross, pop, color, erase; ID is the whole list.','list L "First" "Second" "Third" at 960 540 numbered'],
 ['Text','count','count ID from A to B [at X Y | below ID …] [size 120] [dur 1.5] [prefix "$"] [suffix " km"] [commas] [color C] [font F]','A number that counts from A to B (up or down), easing out. Decimals follow the numbers you give; commas adds thousands separators.','count c from 0 to 1000000 at 960 540 commas'],
 ['Text','type','type ID "WORDS" [at X Y | below ID …] [size 64] [font mono] [color C] [track 0] [cps 18] [nocaret] [instant]','Typewriter: the words appear one character at a time behind a block caret, which blinks once and goes when the line is done. track adds letter-spacing in em (0.4 suits spaced capitals); cps is characters per second.','type t "HELLO, WORLD" at 960 540 size 72 track 0.2'],
 ['Text','font','font F','Font for the text that follows: hand, neat, script, marker, comic, sans, round, serif, mono or "Any Google Font".','font marker'],
 ['Shapes & arrows','box','box [id] around ID [pad 24] | box [id] at X Y W H [fill C] [solid]','Sketchy rectangle around something, or anywhere.','box b1 around ID pad 24'],
 ['Shapes & arrows','circle','circle [id] around ID | circle [id] at X Y R','Hand-drawn ellipse.','circle around ID'],
 ['Shapes & arrows','arrow','arrow [id] from A to B [bend N] [dashed] [color C]','A and B are ids or X,Y points. bend curves it.','arrow from A to B bend -60'],
 ['Shapes & arrows','line','line [id] from A to B [bend N] [dashed]','Like arrow, without the head.','line from A to B'],
 ['Shapes & arrows','bolt','bolt [id] at X Y | left-of ID [size 160] [color C]','A lightning-bolt icon.','bolt at 960 540 size 160'],
 ['Shapes & arrows','icon','icon ID lock|unlock|key|check|cross|pin|clock|warning|globe|person|bolt at X Y [size 120] [color C] [fill C] [dur 0.8]','A simple hand-drawn icon, drawn on stroke by stroke. at is its centre; size its height.','icon k lock at 960 540 size 160'],
 ['Graphs & maps','node','node ID "name" at X Y [r 26] [side below|above|left|right] [color C] [fill C] [size 48] [dur 0.5]','A town or vertex: a hand-drawn circle of radius r with its name beside it (the name is ID.label). Arrows, lines, edges and routes stop at its circle.','node a "Home" at 400 540'],
 ['Graphs & maps','edge','edge [id] A B [label "5 km"] [dashed] [bend N] [color C] [weight 3.5] [size 40] [dur 0.6]','A road between two nodes, clipped at their circles, with an optional label in the middle (id.label). Without an id it is called A-B.','edge a b label "5 km"'],
 ['Graphs & maps','route','route A B C … [loop] [color orange] [weight 12] [dur 0.7] [id R]','Traces a highlighted path through the nodes in order, one leg at a time, with a moving pen dot; each node pops as it is reached. loop returns to the first node. dur is per leg.','route a b c d loop'],
 ['Charts','plot','plot ID "n^2" [at X Y W H] [color C] [label "…"] [xmax 10] [ymax 50] [xlabel "n"] [ylabel "time"] [dur 1.2]','Rough axes plus a growth curve drawn on. Formulas: 1, log n, n, n log n, n^2, n^3, 2^n, n! (O(n^2) also works). Plots with the same box share one set of axes, so curves can be compared; curves that outgrow ymax leave through the top. The curve name is ID.label.','plot p1 "n^2" at 960 560 1100 640 color blue'],
 ['Marks','underline','underline ID [color C]','Hand-drawn underline.','underline ID'],
 ['Marks','strike','strike ID','Strikes it through (red unless you pick a colour).','strike ID'],
 ['Marks','cross','cross ID','Crosses it out.','cross ID'],
 ['Marks','highlight','highlight ID [color yellow]','Marker highlight behind it.','highlight ID'],
 ['Emphasis','zap','zap ID [keep]','Lightning strike with flash and shake; keep leaves the bolt.','zap ID'],
 ['Emphasis','pop','pop ID','A quick bounce.','pop ID'],
 ['Emphasis','shake','shake ID','Shakes it side to side.','shake ID'],
 ['Emphasis','scale','scale ID N','Grows or shrinks it.','scale ID 1.5'],
 ['Emphasis','color','color ID C','Changes its colour.','color ID red'],
 ['Emphasis','move','move ID to X Y | to ID | by DX DY [dur S]','Glides it (and its marks) somewhere.','move ID by 200 0'],
 ['Emphasis','erase','erase ID','Fades it (and its marks) away.','erase ID'],
 ['Emphasis','glitch','glitch ID [out] [dur 0.9]','A digital short-circuit: jitter, a cyan/red RGB split and sliced flicker, then it settles back. out ends in a CRT-style collapse and removes it from the board (like erase).','glitch ID out'],
 ['Emphasis','sparks','sparks ID | sparks at X Y [color yellow] [n 14] [size 220] [dur 0.7]','A burst of hand-drawn sparks flying out from the middle of ID (or from X Y) and fading. Leaves nothing behind. Run it with + beside glitch … out for a short circuit.','sparks ID color pink'],
 ['Emphasis','stretch','stretch ID W [H] [at X Y] [below ID] [gap 18] [dur 0.9]','Stretches it so its ink is W px wide (and H px tall, if given), optionally gliding its centre to X Y. below ID sits it gap px under that text\'s ink (its baseline), keeping at X as the centre. Turns an "=" into a long double rule, a dash into a baseline, a box into a banner.','stretch ID 1200 24 at 960 700'],
 ['Emphasis','sweep','sweep ID [color spark] [dur 0.9]','A glint of light that sweeps across text from left to right, lighting the letters in the colour (white-hot in the middle on light boards); shapes brighten as it passes. On a group or lockup it crosses all the parts as one.','sweep ID'],
 ['Camera','zoom','zoom ID [factor 1.6] | zoom at X Y factor F | zoom reset','Camera push-in and back out.','zoom ID factor 1.6'],
 ['Camera','pan','pan to X Y | to ID | by DX DY | reset [dur 0.9]','Slides the camera so X Y (or ID) is in the middle, keeping the current zoom.','pan to 1200 540'],
 ['Layout','group','group ID a b c …','Treats several things as one: move, center, erase, pop, shake, scale, color and keep act on all of them. Draws nothing.','group g a b c'],
 ['Layout','center','center ID [x|y] [at X Y] [dur 0.7]','Glides it (a group, list, plot…) so its middle sits at the board centre, or at X Y. x or y centres in one direction only.','center g'],
 ['Brand','lockup','lockup ID [at X Y] [size 200] [from TEXT] [rule ID] [color C] [accent spark] [monogram] [dur 1] [instant]','The First Principles Engineer logo: FIRST (typed) / Principles (handwritten) / an accent double rule / ENGINEER (typed), plus a spark. from adopts a text already on the board as the P: it glides and resizes into place, and its size sets the logo size. rule adopts an element, such as an "=", and stretches it into the rule. monogram draws the compact square mark instead. Parts: ID.first, ID.p, ID.rest, ID.rule, ID.eng, ID.spark (monogram: ID.box, ID.p, ID.rule, ID.spark). ID is the whole logo.','lockup brand at 960 540'],
 ['Narration','say','say "words"','Voice-over for the lines that follow. Shown as a teleprompter and on the timeline; the drawing keeps going while you speak, and the next say waits until this one has had time to be said.','say "Here is a tiny puzzle."'],
 ['Narration','beat','beat','In Present, the drawing waits here until you press Space, so it follows your narration. In the editor it just plays through.','beat'],
 ['Narration','mark','mark "label"','A named marker on the timeline for your editor. Draws nothing.','mark "zap"'],
 ['Narration','wpm','wpm 150','How fast you speak, used to time say lines (words per minute). Put it at the top.','wpm 150'],
 ['Narration','pace','pace 1.25','Multiplies every wait and hold, for more breathing room. Put it at the top.','pace 1.25']
];
```
