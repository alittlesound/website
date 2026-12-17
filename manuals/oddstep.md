# Oddstep 1.1.1

*User manual · alittlesound studios*

![The Oddstep editor](images/Oddstep.png)

Oddstep is a probability drum sequencer. It plays sixteen tracks of up to 64 steps, and every step has its own
chance of playing, its own velocity, length, ratchet and timing, each with a chance to vary. You decide how much is
left to chance, so a beat can stay tight, breathe a little, or keep surprising you. Its "controlled chance" ideas were
inspired by a discontinued Eurorack sequencer (more in [Copyright and licences](#copyright-and-licences)).

## At a glance

- **MIDI effect**: it makes MIDI notes for a drum instrument, it doesn't make sound.
- **Formats**: Audio Unit (Logic's MIDI FX slot), VST3 and CLAP on macOS; VST3 and CLAP on Windows.
- **16 tracks**, shown 8 at a time (**Tracks 1–8** / **Tracks 9–16**). Each track plays one note, on its own MIDI
  channel. They start on channel 10 with a General MIDI drum kit.
- **Up to 64 steps** per track, in four pages of 16. Every track can have its own length, clock division, direction
  and swing, so tracks can run against each other (polymeter).
- **Per-step chance** for the note, velocity, gate length and ratchets (1–4 hits, even, speeding up or slowing
  down), plus tie and nudge.
- **Dice** on every lane, on a track, on a step and on the whole pattern, with an amount from gentle to total.
- **Seed** lock to repeat a roll, **Capture** and **Slip** to loop and slowly bend what you just heard.
- **Undo**, **Freeze** / **Revert**, and **Init** at three sizes.
- **Drag MIDI**: drag 1–32 bars of the pattern, or of one track, straight into your DAW.

## Installing

Oddstep runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Oddstep-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Oddstep.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Oddstep.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Oddstep.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Oddstep doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Oddstep-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Oddstep.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Oddstep.clap` | `C:\Program Files\Common Files\CLAP` |

    `Oddstep.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Oddstep is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Oddstep in your DAW](#using-oddstep-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Oddstep is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows under "Odd" in the name at the top left of the editor, and for 2 seconds every 30 seconds no new
notes start, and the notes that are playing end.

**Drag MIDI** is part of the full version. In demo mode, pressing it opens the licence panel instead
("Drag MIDI is part of the full version. Enter your licence key to use it."). The same happens when you drag a
track's name.

### Entering your key

1. Buy Oddstep on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the name at the top left (the red dot and **Oddstep**). The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Oddstep checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Oddstep in your projects.

After that, Oddstep works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Oddstep to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Oddstep key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Oddstep in front of a drum instrument (see [Using Oddstep in your DAW](#using-oddstep-in-your-daw)). Its
    tracks start on MIDI channel 10 with General MIDI drum notes: track **A** is the kick (C1), **B** the snare (D1),
    **C** the closed hi-hat (F#1).
2. Start your DAW's transport. Oddstep plays only while the transport runs, locked to the song position.
3. Click some steps in row **A** for a kick pattern, in row **B** for snares and in row **C** for hats. A step lights
    up red when it's on.
4. Click the **Note chance** tab under the grid and drag a few of the hi-hat bars down to 50% or so. Those hits now
    play only some of the time.
5. Click the **Ratchet** tab and raise the **Repeats** bar of a hat step to 3 or 4 for a roll.
6. Raise **Swing** at the top to 56% or 58% for a looser feel.
7. When a variation sounds right, click **Seed** so it repeats exactly, then drag **Drag MIDI** into your DAW to keep
    it as a MIDI clip.

## The panel

The editor has four parts: the **header** along the top, the **step grid** with its track names on the left, the
**lanes** under the grid, and the **inspector** on the right, which shows either one step (**STEP INSPECTOR**) or
one track (**TRACK SETTINGS**).

Many controls show a tooltip when you hold the mouse over them.

### Header

From left to right:

| Control | Range | What it does |
|---|---|---|
| The name (red dot and **Oddstep**) | | Opens the licence panel. |
| **16 steps** | 1–64 steps, default 16 | The pattern length. Click it for a number pad. Every track uses this length unless it has its own (in its track settings). |
| **Swing** | 50–75 %, default 50 % | Delays every second step. 50 % is straight; 75 % pushes the off-beat step half a step late. A track can have its own swing. |
| **Undo** | | Takes back the last change (up to 64 changes). |
| **Freeze** | | Remembers the whole pattern as it is now (the button shows **Frozen** for a moment). |
| **Revert** | | Brings back the pattern you froze. Lit once you've used **Freeze**. **Undo** takes a revert back. |
| **Init all** | | Every track and the pattern settings back to a new instance's values. Each track keeps its MIDI channel and note. **Undo** brings it all back. |
| **Capture** | on / off | Keeps looping the last steps each track played. See [Capture and Slip](#capture-and-slip). |
| Capture length (**16**) | 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32, 48 or 64 steps, default 16 | How many steps **Capture** keeps. |
| **Slip** | 0–50 % in steps of 5, default 0 % | When a loop is captured, the chance each step plays fresh dice each time round. |
| **Seed** | on / off, default off | Off: the dice roll again every time the pattern comes round. On: every pass plays the same rolls. See [Seed](#seed-same-rolls-or-new-ones). |
| Dice button | | Randomizes every track by the **Dice amount**. **Alt-click**: a new roll (a new seed) that leaves your steps as they are. |
| Window size (**100%**) | 75 %, 100 %, 150 %, 200 % | The size of the editor. At 100 % it is 1200 × 804. The size is saved with your project. |
| **Drag MIDI** | | Drag it into your DAW for a MIDI clip of the pattern. See [Drag MIDI](#drag-midi). |
| Bars (**8 bars**) | 1, 2, 4, 8, 16 or 32 bars, default 8 | How long the dragged clip is. |

### The number pad

The pattern length and a track's length are set on a small number pad. Click the digits, then **OK**. **DEL** takes
off the last digit, and clicking anywhere outside the pad closes it without changing anything. Where your DAW passes
the keyboard on to the plug-in, you can also type the digits and press **Return** (or **Escape** to cancel). Digits
that would go past the highest value are greyed out.

### Track pages and step pages

The row of buttons above the grid:

| Control | What it does |
|---|---|
| **Tracks 1–8** / **Tracks 9–16** | Which eight of the sixteen tracks the grid shows (A–H or I–P). All sixteen always play. |
| **1**, **2**, **3**, **4** | Which 16 steps the grid and the lanes show: steps 1–16, 17–32, 33–48 or 49–64. A page is greyed out when no track is long enough to reach it. |
| **Copy page** | Copies the page you're looking at (the button shows **Copied**). |
| **Paste to…** | Pastes the copied page onto page 1, 2, 3 or 4. Lit once you've copied a page. |
| **Fill all pages** | Copies this page's 16 steps onto the other three pages (the button shows **Filled**). |
| **This track** / **All tracks** | Whether **Paste to…** and **Fill all pages** work on the selected track only, or on all sixteen tracks at once. |

A quick way to build a 64-step pattern: make the first 16 steps, click **Fill all pages**, set the length to 64, then
change a few steps on pages 2–4.

### Track names

Each row of the grid starts with its track's name: a letter (**A** to **P**), its MIDI channel and its note (for
example **Ch10 C1**). If the track has its own length, **len** and the number follow. The selected track has a red
outline.

- **Click a track name** to select the track and show its settings in the inspector.
- **Drag a track name** into your DAW for a MIDI clip of just that track (full version).
- **M** mutes the track. A muted track's name turns grey.

### The step grid

Each square is one step. A step that is on is red; the paler the red, the lower its note chance. Small white ticks at
the bottom of a step show its ratchet repeats. Grey squares are past the end of that track's length and don't play.
While the transport runs, a dark mark at the top of a step shows where each track is.

| Action | What it does |
|---|---|
| Click an empty step | Turns it on and selects it. |
| Click a step that is on | Selects it (the inspector shows it). Click it again to turn it off. |
| Drag along a row | Starting on an empty step: turns on every step you pass. Starting on the selected step: turns them off. |
| **Right-click** or **Alt-click** a step | Selects it without turning it on or off. |

## The lanes

Under the grid are the tabs **Note chance**, **Velocity**, **Gate length** and **Ratchet**. Each tab shows the
settings of the **selected track** for the 16 steps of the current page, as bars: one lane per setting (one lane on
the Note chance tab, three on the others). The value is printed under each step that is on; steps that are off show
a paler bar.

- **Click or drag the bars** to set the values. Dragging across a lane draws a curve.
- **Alt-drag** sets the same value on every step of the track (all its steps, not just this page).
- A faint dot under each step marks the track's steps; the dot of the playing step turns into a dark line.

On the left of each lane:

| Control | What it does |
|---|---|
| **M** | Switches the lane off. The track then uses the lane's neutral value (see the table below), but what you drew is kept and comes back when you switch it on again. **Alt-click** (or **Shift-click**): that lane on every track. |
| Dice button | Randomizes this lane by the **Dice amount**, on the steps that are on. The **Note chance** lane's dice also chooses which steps are on. **Alt-click** (or **Shift-click**): that lane on every track. |
| **Init** | Sets this lane back to a new step's value on every step of the track, and switches the lane on if it was off (the button shows **Done**). **Alt-click** (or **Shift-click**): on every track. |

**Dice amount** (at the right of the tabs, 10–100 %, default 40 %) sets how far every dice button moves values: 10 %
nudges them a little from where they are, 100 % rolls them anywhere in their range.

### Note chance tab

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Note chance** | 0–100 % | 100 % | The chance the step plays at all, each time it comes round. | The step always plays. |

### Velocity tab

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Velocity** | 1–127 | 100 | How hard the step plays. | Velocity 100. |
| **Variation chance** | 0–100 % | 0 % | The chance the velocity changes this time. | No change. |
| **Range** | ±0–64 | ±20 | How far it can change, up or down (never below 1 or above 127). | No change. |

### Gate length tab

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Length** | 5–100 % of a step | 50 % | How long the note is. | 50 %. |
| **Variation chance** | 0–100 % | 0 % | The chance the length changes this time. | No change. |
| **Range** | ±0–50 % | ±20 % | How far it can change (it stays between 5 % and 100 %). | No change. |

Many drum sounds play to the end whatever the note length, but it matters for sounds that stop when the note ends
(open hi-hats, some samplers, choke groups).

### Ratchet tab

A ratchet plays the step as 2, 3 or 4 quick hits inside the step's time.

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Repeats** | 1–4 hits | 1 | How many hits the step plays when it ratchets. | No ratchets at all. |
| **Ratchet chance** | 0–100 % | 100 % | The chance a step with 2 or more repeats ratchets this time. Otherwise it plays one hit. | It always ratchets. |
| **Variation chance** | 0–100 % | 0 % | The chance the number of hits changes this time, to a different count between 2 and 4. On a step with 1 repeat, the chance it ratchets anyway, with 2–4 hits. | The count never changes. |

The **Ratchet type** (in the step inspector) shapes the hits: **Even** spaces them evenly, **Accel** speeds them up
(the gaps get shorter) and **Decel** slows them down (the gaps get longer). Each hit lasts the note's length or 80 %
of the gap to the next hit, whichever is shorter.

## The step inspector

Select a step (click it in the grid or in a lane) and the inspector shows **STEP INSPECTOR**, **Track B · Step 1**
and every setting of that step. Click or drag along a row to set it: the left end is the lowest value, the right end
the highest.

| Setting | Range | Default | What it does |
|---|---|---|---|
| **Step** | Off / On | Off | Whether the step plays. Click to switch. |
| **Note chance** | 0–100 % | 100 % | The chance the step plays. |
| **Velocity** | 1–127 | 100 | How hard it plays. |
| **Velocity var. chance** | 0–100 % | 0 % | The chance the velocity changes. |
| **Velocity range** | ±0–64 | ±20 | How far the velocity can change. |
| **Gate length** | 5–100 % | 50 % | The note's length, as a share of the step. |
| **Length var. chance** | 0–100 % | 0 % | The chance the length changes. |
| **Length range** | ±0–50 % | ±20 % | How far the length can change. |
| **Ratchet repeats** | 1x–4x | 1x | Hits in the step when it ratchets. |
| **Ratchet type** | Even, Accel, Decel | Even | How the hits are spaced. Click to step through the three. |
| **Ratchet chance** | 0–100 % | 100 % | The chance it ratchets. |
| **Ratchet var. chance** | 0–100 % | 0 % | The chance the number of hits changes. |
| **Tie to next** | No / Yes | No | Yes: the note is held until the next step starts (a legato note). Click to switch. Overrides the gate length. |
| **Nudge (early ‹ › late)** | −50 % to +50 % of a step | 0 % | Plays the step early (left) or late (right). **Double-click** to set it back to 0 %. |

At the bottom:

| Button | What it does |
|---|---|
| **Copy step** | Copies all the settings of this step. |
| **Paste step** | Appears after **Copy step**: puts the copied settings onto the selected step. |
| **Randomize step** | Turns the step on and moves its note chance, velocity, velocity variation, gate length, length variation, ratchets and ratchet chance by the **Dice amount**. |

## Track settings

Click a track's name to see **TRACK SETTINGS** for that track in the inspector.

| Setting | Choices | Default | What it does |
|---|---|---|---|
| **MIDI channel** | Channel 1–16 | 10 | The channel the track's notes go out on. |
| **Note** | any MIDI note | see the table below | The note the track plays. Drag up or down on it to change it, a semitone at a time (hold **Shift** for finer control). |
| **Length** | 0–64 steps | Pattern | The track's own length. Click it for a number pad; 0 means "use the pattern's length". With different lengths, tracks drift against each other and line up again later. |
| **Clock division** | 1/32, 1/16T, 1/16, 1/8T, 1/8, 1/4 | 1/16 | How long each step is. T is a triplet. |
| **Direction** | Forward, Backward, Pendulum, Random | Forward | The order the steps play in. **Pendulum** goes to the end and back without repeating the end steps. **Random** picks a step at random each time. |
| **Swing** | Pattern swing, 50–75 % | Pattern | The track's own swing, or the pattern's. |
| **Learn note** | | | Click it (it says **Play a note…**), then play a note on your keyboard into Oddstep: that note becomes the track's note. Click again to cancel. |

**SET ALL STEPS** sets one value on every step of the track (up to its length): **Note chance**, **Velocity**,
**Velocity var. chance**, **Gate length**, **Length var. chance**, **Ratchet chance** and **Nudge**. A slider shows
**mixed** when the steps don't all have the same value.

At the bottom:

| Button | What it does |
|---|---|
| **Randomize all tracks** | Randomizes every track by the **Dice amount** (as the dice button in the header). |
| **Init track** | This track back to a new instance's values: steps cleared, the pattern's length and swing, 1/16, Forward, every lane switched on, unmuted. It keeps its MIDI channel and note. **Undo** brings it back. |
| **Randomize track** | Randomizes every lane of this track by the **Dice amount**, including which steps are on. |

### The default kit

Every track starts on MIDI channel 10 with a General MIDI drum note. Oddstep shows note names with middle C (MIDI note
60) as C3, as Logic and Ableton Live do.

| Track | Note | MIDI note | General MIDI sound |
|---|---|---|---|
| A | C1 | 36 | Kick |
| B | D1 | 38 | Snare |
| C | F#1 | 42 | Closed hi-hat |
| D | Bb1 | 46 | Open hi-hat |
| E | Eb1 | 39 | Hand clap |
| F | C#1 | 37 | Side stick (rim) |
| G | G1 | 43 | High floor tom |
| H | B1 | 47 | Low-mid tom |
| I | D2 | 50 | High tom |
| J | C#2 | 49 | Crash cymbal |
| K | Eb2 | 51 | Ride cymbal |
| L | F1 | 41 | Low floor tom |
| M | Ab1 | 44 | Pedal hi-hat |
| N | Ab2 | 56 | Cowbell |
| O | F#2 | 54 | Tambourine |
| P | Bb3 | 70 | Maracas |

## Dice and randomizing

Oddstep has dice at four sizes. All of them use the **Dice amount** (10–100 %, default 40 %): low amounts move values
a little from where they are, 100 % rolls them anywhere. Every roll can be taken back with **Undo**.

| Dice | Where | What it changes |
|---|---|---|
| Lane dice | Left of each lane | That lane on the selected track, on the steps that are on. The Note chance lane's dice also picks which steps are on. **Alt-click**: that lane on every track. |
| **Randomize step** | Step inspector | The selected step (and turns it on). |
| **Randomize track** | Track settings | Every lane of the selected track, including which steps are on. |
| **Randomize all tracks**, or the header dice | Track settings, header | Every lane of every track, including which steps are on. |

The dice keep ratchets occasional, so a pattern doesn't turn into one long roll.

If a roll goes too far, use **Undo**. Before you start rolling, click **Freeze**: **Revert** then always takes you
back to that point, however many changes you've made since.

## Seed: same rolls or new ones

Every chance in Oddstep (note chance, the variations, ratchet chance, Random direction) is decided by the dice, and
the dice follow a **seed**.

- **Seed off** (the default): the dice roll again every time the pattern comes round, so the pattern keeps changing.
  The rolls are tied to the song position, so playing the same bars of your song again gives the same result.
- **Seed on**: every pass of each track plays the same rolls. You hear one fixed variation, and **Drag MIDI** exports
  exactly that.
- **Alt-click the header dice** for a new roll: a new seed, a different set of chances, while your steps stay as they
  are. With the seed on, this is how you try another fixed variation.

Each new copy of Oddstep starts with its own seed.

## Capture and Slip

**Capture** freezes what you're hearing into a loop. Click it while the transport runs and each track keeps
looping the last steps it played (16 to start with; set 2–64 with the menu next to it), with the same dice rolls, so
the notes, velocities and ratchets come back as you heard them. Click **Capture** again to let go.

**Slip** (0–50 %) lets a captured loop drift. After the first time round, each captured step has that chance, each
pass, to play fresh dice instead. At 5–10 % the loop changes slowly; at 50 % it wanders a lot.

The loop belongs to the place in your song where you pressed **Capture**: before that point the pattern plays as
usual. While a loop is captured, **Drag MIDI** starts the clip from that point, so the file holds the loop.

## Drag MIDI

**Drag MIDI** turns the pattern into a MIDI clip you can drop into your DAW (full version only).

1. Pick the clip's length with the menu next to it: **1**, **2**, **4**, **8**, **16** or **32 bars**.
2. Press on **Drag MIDI** and drag it onto a MIDI track in your DAW (or onto the desktop for a MIDI file).

The clip holds every track that isn't muted, each on its own MIDI channel, in 4/4 at the DAW's tempo. It starts from
the beginning of the song (or from the Capture point, when a loop is captured) and plays the steps, chances and
variations exactly as Oddstep would play them there.

To export one track, drag its **name** from the left of the grid instead.

To keep exactly the variation you just heard, turn **Seed** on before you drag.

## Clock and transport

- Oddstep has no clock of its own. It plays while your DAW's transport runs and follows the DAW's tempo and song
  position, counting every track from the start of the song: a 16-step track at 1/16 starts each bar on step 1.
- When you stop the transport, or jump to another place (a loop, a locate), the notes that are playing end.
- A change of tempo in the DAW takes effect straight away.
- MIDI you play into Oddstep passes through to the instrument, so you can still play it by hand.

## Using Oddstep in your DAW

Oddstep makes MIDI, so it goes in front of an instrument. All its tracks start on MIDI channel 10 with General MIDI
drum notes, so a General MIDI drum kit plays them straight away.

### Logic Pro (Audio Unit)

**One drum instrument:** put Oddstep in the **MIDI FX** slot of a software instrument track that holds a drum
instrument (**MIDI FX > Audio Units > alittlesound > Oddstep**). Logic's own drum instruments play every channel,
so all sixteen tracks reach it.

**Several instruments, one per Oddstep track:**

1. Put Oddstep in the **MIDI FX** slot of one software instrument track (the "sequencer track").
2. Give each Oddstep track its own **MIDI channel** in its track settings.
3. On each instrument track, in the track inspector, set **Internal MIDI In** to the sequencer track, then **MIDI In
    Channel** to that Oddstep track's channel.
4. Turn on **Input Monitoring** (or **Record Enable**) on those tracks, so they play what they receive.

### Ableton Live (VST3)

Live doesn't load Audio Unit MIDI effects, so use the VST3.

1. Load Oddstep (VST3) on a MIDI track.
2. On the track with your instrument, set **MIDI From** to the Oddstep track, then to **Oddstep** in the box below.

Live can't pick a MIDI channel from a plug-in, so that track receives all of Oddstep's tracks together. To play each
Oddstep track on its own sound, use a **Drum Rack**: give each Oddstep track a different note and put the sound you
want on that note's pad (a pad can hold any instrument). Oddstep's default notes already match the Drum Rack's pads
from C1 up: track **A** plays the C1 pad, **B** the D1 pad and so on.

### Bitwig Studio, Reaper and others (VST3 or CLAP)

- **Bitwig Studio**: put Oddstep before the instrument in the track's device chain.
- **Reaper**: put Oddstep in the instrument track's FX chain, before the instrument.
- **Other DAWs**: put Oddstep on the instrument's track, before the instrument, or send its MIDI output to the
  instrument's track.

### Drum kits and drum racks

Each Oddstep track plays one note. To play a different drum, set the track's **Note**: drag on it, or click **Learn
note** and hit the pad or key you want. The note names use middle C = C3, so they match the pad names in Logic and
Live. To send tracks to different instruments, give them different **MIDI channels**.

## MIDI

- **MIDI out**: each track sends its note on its own MIDI channel (1–16, default 10), with the step's velocity.
- **MIDI in**: everything you play into Oddstep passes straight through to the instrument. A note played in is also
  how **Learn note** sets a track's note.
- **Automation**: your DAW can automate and record **Pattern Length** (1–64), **Swing** (50–75 %), **Seed Lock** and
  **Mute A** to **Mute P**. Everything else (the steps, the track settings, Capture and Slip) is saved with your
  project but isn't automatable.
- Oddstep doesn't respond to MIDI CCs, and it has no MIDI learn for its controls.
- The editor's state (the track and page you were looking at, the tab, the window size, the Drag MIDI length) is saved
  with your project too.

## Tips

- **Ghost notes:** put low-velocity snare steps between the main hits and give them a note chance of 20–40 %.
- **Living hats:** fill a hi-hat row, then set **Velocity var. chance** to 50 % and **Velocity range** to ±30 with
  **SET ALL STEPS**.
- **Fills that come and go:** give the last few steps of a tom track 3 or 4 **Repeats** with **Accel**, and a
  **Ratchet chance** of 25 %.
- **Polymeter:** set a percussion track's **Length** to 5, 7 or 12 steps against a 16-step pattern. It lines up again
  only every few bars.
- **Half-time and double-time:** set one track's **Clock division** to 1/8 or 1/32 while the rest stay on 1/16.
- **Laid-back snare:** nudge the snare steps +10 to +20 %.
- **A/B a crazy idea:** click **Freeze**, roll the dice as much as you like, then **Revert** if you preferred it
  before.

## Troubleshooting

**I hear nothing.**
Start your DAW's transport: Oddstep only plays while it runs. Check that some steps are on, that the tracks aren't
muted (**M**), and that the instrument listens on the tracks' MIDI channel (10 to start with). In Ableton Live, check
the instrument track's **MIDI From** setting, and that its monitoring lets the incoming MIDI through.

**Notes drop out for a moment every 30 seconds.**
That's demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Drag MIDI opens the licence panel.**
Drag MIDI is part of the full version. Enter your licence key.

**The dragged clip isn't what I just heard.**
With **Seed** off, the dice roll differently on every pass, and the clip holds the passes from the start of the song.
Turn **Seed** on, listen, and drag again.

**Some steps can't be clicked.**
They're past the end of that track's length (grey). Make the pattern or the track longer.

**Page 2, 3 or 4 is greyed out.**
No track is long enough to reach it. Set the pattern length (or a track's length) above 16.

**Oddstep doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects. Install the VST3 and rescan.

**I can't type in the number pad.**
Some DAWs don't pass the keyboard on to plug-ins. Click the digits on the pad instead.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/oddstep/manual/>, with a PDF to
download.

For help with Oddstep, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Oddstep is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Oddstep uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Oddstep's "controlled chance" features were inspired by a discontinued Eurorack
sequencer; it is not made, approved or supported by that module's makers, and uses none of its firmware, manual text
or panel design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
