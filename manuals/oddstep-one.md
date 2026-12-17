# Oddstep One 1.1.1

*User manual · alittlesound studios*

![The Oddstep One editor](images/OddstepOne.png)

Oddstep One is a probability step sequencer for one instrument: one track of up to 64 steps, all on screen at once.
Every step has its own chance of playing, its own pitch, velocity, length, ratchet and timing, each with a chance to
vary, and the notes stay in the scale you choose. Use it for basslines, arpeggio-like lines and melodies that keep
moving, or switch it to drum mode to play a single drum. Its "controlled chance" ideas were inspired by a discontinued
Eurorack sequencer (more in [Copyright and licences](#copyright-and-licences)).

## At a glance

- **MIDI effect**: it makes MIDI notes for an instrument, it doesn't make sound.
- **Formats**: Audio Unit (Logic's MIDI FX slot), VST3 and CLAP on macOS; VST3 and CLAP on Windows.
- **One track of up to 64 steps**, shown as four rows of 16, with its own MIDI channel, clock division, direction and
  swing.
- **Melodic or drum**: melodic steps play notes of a scale (15 scales, any root, or your own); drum mode plays one
  fixed note.
- **Per-step chance** for the note, pitch, velocity, gate length and ratchets (1–4 hits, even, speeding up or slowing
  down), plus tie and nudge.
- **Dice** on every lane, on the track, on a step and on the whole pattern, with an amount from gentle to total.
- **Seed** lock to repeat a roll, **Capture** and **Slip** to loop and slowly bend what you just heard.
- **Undo**, **Freeze** / **Revert**, and **Init** at three sizes.
- **Drag MIDI**: drag 1–32 bars of the pattern straight into your DAW.

## Installing

Oddstep One runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `OddstepOne-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `OddstepOne.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `OddstepOne.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `OddstepOne.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Oddstep One doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `OddstepOne-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `OddstepOne.vst3` | `C:\Program Files\Common Files\VST3` |
    | `OddstepOne.clap` | `C:\Program Files\Common Files\CLAP` |

    `OddstepOne.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Oddstep One is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Oddstep One in your DAW](#using-oddstep-one-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Oddstep One is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows under "Odd" in the name at the top left of the editor, and for 2 seconds every 30 seconds no
new notes start, and the notes that are playing end.

**Drag MIDI** is part of the full version. In demo mode, pressing it opens the licence panel instead
("Drag MIDI is part of the full version. Enter your licence key to use it.").

### Entering your key

1. Buy Oddstep One on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the name at the top left (the red dot, **Oddstep** and the **ONE** tag). The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Oddstep One checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Oddstep One in your projects.

After that, Oddstep One works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Oddstep One to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Oddstep One key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Oddstep One in front of a synth or other instrument (see
    [Using Oddstep One in your DAW](#using-oddstep-one-in-your-daw)). It sends on MIDI channel 1, starting from C3.
2. Start your DAW's transport. Oddstep One plays only while the transport runs, locked to the song position.
3. Click some steps in the **Steps 1–16** row. A step lights up red when it's on.
4. Click the **Pitch** tab under the grid and drag the **Note** bars up and down. The notes stay in the scale shown at
    the top (**C Natural minor** to start with); click it to choose another.
5. On the Pitch tab, raise a few **Variation chance** bars to 30–50 %: those steps now sometimes move up or down the
    scale, by up to their **Range**.
6. Try the **Note chance** tab: steps below 100 % play only some of the time.
7. When a variation sounds right, click **Seed** so it repeats exactly, then drag **Drag MIDI** into your DAW to keep
    it as a MIDI clip.

## The panel

The editor has four parts: the **header** along the top, the **track bar** and the **step grid** (four rows of 16
steps), the **lanes** under the grid, and the **inspector** on the right, which shows either one step (**STEP
INSPECTOR**) or the track (**TRACK SETTINGS**).

Many controls show a tooltip when you hold the mouse over them.

### Header

From left to right:

| Control | Range | What it does |
|---|---|---|
| The name (red dot, **Oddstep** and the **ONE** tag) | | Opens the licence panel. |
| **16 steps** | 1–64 steps, default 16 | The pattern length. Click it for a number pad. The track uses this length unless it has its own (in the track settings). |
| Scale (**C Natural minor**) | | The root and scale the melodic notes use. Click it to open the scale picker. See [Scale](#scale). |
| **Swing** | 50–75 %, default 50 % | Delays every second step. 50 % is straight; 75 % pushes the off-beat step half a step late. The track can have its own swing. |
| **Undo** | | Takes back the last change (up to 64 changes). |
| **Freeze** | | Remembers the whole pattern as it is now (the button shows **Frozen** for a moment). |
| **Revert** | | Brings back the pattern you froze. Lit once you've used **Freeze**. **Undo** takes a revert back. |
| **Capture** | on / off | Keeps looping the last steps the track played. See [Capture and Slip](#capture-and-slip). |
| Capture length (**16**) | 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32, 48 or 64 steps, default 16 | How many steps **Capture** keeps. |
| **Slip** | 0–50 % in steps of 5, default 0 % | When a loop is captured, the chance each step plays fresh dice each time round. |
| **Seed** | on / off, default off | Off: the dice roll again every time the pattern comes round. On: every pass plays the same rolls. See [Seed](#seed-same-rolls-or-new-ones). |
| Dice button | | Randomizes the pattern by the **Dice amount**. **Alt-click**: a new roll (a new seed) that leaves your steps as they are. |
| Window size (**100%**) | 75 %, 100 %, 150 %, 200 % | The size of the editor. At 100 % it is 1200 × 804. The size is saved with your project. |
| **Drag MIDI** | | Drag it into your DAW for a MIDI clip of the pattern. See [Drag MIDI](#drag-midi). |
| Bars (**8 bars**) | 1, 2, 4, 8, 16 or 32 bars, default 8 | How long the dragged clip is. |

### The number pad

The pattern length and the track's length are set on a small number pad. Click the digits, then **OK**. **DEL** takes
off the last digit, and clicking anywhere outside the pad closes it without changing anything. Where your DAW passes
the keyboard on to the plug-in, you can also type the digits and press **Return** (or **Escape** to cancel). Digits
that would go past the highest value are greyed out.

### Track bar and row buttons

The row of buttons above the grid:

| Control | What it does |
|---|---|
| Track bar (**Melodic · Ch 1 · C3 · 1/16 · Forward · 16 steps**) | Sums up the track: drum or melodic, MIDI channel, note, clock division, direction and length. Click it to show the track settings in the inspector. |
| **Mute** | Silences the track. |
| **Init all** | The steps, the track settings and the pattern settings back to a new instance's values (the button shows **Done**). The track keeps its MIDI channel, note and drum/melodic setting. **Undo** brings it all back. |
| **Copy row** | Copies the 16 steps of the selected row (the button shows **Copied**). |
| **Paste to…** | Pastes the copied row onto **Steps 1–16**, **Steps 17–32**, **Steps 33–48** or **Steps 49–64**. Lit once you've copied a row. |
| **Fill all rows** | Copies the selected row's 16 steps onto the other three rows (the button shows **Filled**). |

A quick way to build a 64-step pattern: make the first 16 steps, click **Fill all rows**, set the length to 64, then
change a few steps in the other rows.

### The step grid

The grid shows all 64 steps, 16 to a row. The label on the left of each row (**Steps 1–16**, **Steps 17–32**,
**Steps 33–48**, **Steps 49–64**) picks which 16 steps the lanes below show; the selected row's label is red. Clicking
a step also selects its row.

A step that is on is red; the paler the red, the lower its note chance. Small white ticks at the bottom of a step show
its ratchet repeats. Grey squares are past the end of the track's length and don't play. While the transport runs, a
dark mark at the top of a step shows where the track is.

| Action | What it does |
|---|---|
| Click an empty step | Turns it on and selects it. |
| Click a step that is on | Selects it (the inspector shows it). Click it again to turn it off. |
| Drag along a row | Starting on an empty step: turns on every step you pass. Starting on the selected step: turns them off. |
| **Right-click** or **Alt-click** a step | Selects it without turning it on or off. |

## The lanes

Under the grid are the tabs **Note chance**, **Velocity**, **Pitch**, **Gate length** and **Ratchet**. Each tab shows
the steps of the selected row as bars: one lane per setting (one lane on the Note chance tab, three on the others).
The value is printed under each step that is on; steps that are off show a paler bar. In drum mode the Pitch tab reads
**Pitch (off)** and can't be chosen.

- **Click or drag the bars** to set the values. Dragging across a lane draws a curve.
- **Alt-drag** sets the same value on every step of the track (all its steps, not just this row).
- A faint dot under each step marks the track's steps; the dot of the playing step turns into a dark line.

On the left of each lane:

| Control | What it does |
|---|---|
| **M** | Switches the lane off. The track then uses the lane's neutral value (see the tables below), but what you drew is kept and comes back when you switch it on again. |
| Dice button | Randomizes this lane by the **Dice amount**, on the steps that are on. The **Note chance** lane's dice also chooses which steps are on. |
| **Init** | Sets this lane back to a new step's value on every step, and switches the lane on if it was off (the button shows **Done**). |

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

### Pitch tab

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Note** | 14 scale steps down to 21 up | the root | The step's note, counted in steps of the scale. The bar shows the note name. | Every step starts from the root (pitch variation still applies). |
| **Variation chance** | 0–100 % | 0 % | The chance the note moves this time. | No movement. |
| **Range** | ±1–7 scale steps | ±2 | How far it can move, up or down. A move is always at least one scale step. | No movement. |

The notes always stay in the scale. In a seven-note scale, 7 scale steps is an octave, so the **Note** lane reaches two
octaves down and three octaves up. The **Base note** in the track settings sets the octave: a **Note** of 0 (the
default) plays the scale's root at or below the base note. With the default C3 base note and a C scale, that is C3.

### Gate length tab

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Length** | 5–100 % of a step | 50 % | How long the note is. | 50 %. |
| **Variation chance** | 0–100 % | 0 % | The chance the length changes this time. | No change. |
| **Range** | ±0–50 % | ±20 % | How far it can change (it stays between 5 % and 100 %). | No change. |

For a legato line, use **Tie to next** in the step inspector: the note is held until the next step starts.

### Ratchet tab

A ratchet plays the step as 2, 3 or 4 quick hits inside the step's time.

| Lane | Range | Default | What it does | Off (M) |
|---|---|---|---|---|
| **Repeats** | 1–4 hits | 1 | How many hits the step plays when it ratchets. | No ratchets at all. |
| **Ratchet chance** | 0–100 % | 100 % | The chance a step with 2 or more repeats ratchets this time. Otherwise it plays one hit. | It always ratchets. |
| **Variation chance** | 0–100 % | 0 % | The chance the number of hits changes this time, to a different count between 2 and 4. On a step with 1 repeat, the chance it ratchets anyway, with 2–4 hits. | The count never changes. |

The **Ratchet type** (in the step inspector) shapes the hits: **Even** spaces them evenly, **Accel** speeds them up
(the gaps get shorter) and **Decel** slows them down (the gaps get longer). Each hit lasts the note's length or 80 %
of the gap to the next hit, whichever is shorter. All the hits of a ratchet play the same note.

## The step inspector

Select a step (click it in the grid or in a lane) and the inspector shows **STEP INSPECTOR**, **Step 1** and every
setting of that step. Click or drag along a row to set it: the left end is the lowest value, the right end the
highest.

| Setting | Range | Default | What it does |
|---|---|---|---|
| **Step** | Off / On | Off | Whether the step plays. Click to switch. |
| **Note chance** | 0–100 % | 100 % | The chance the step plays. |
| **Velocity** | 1–127 | 100 | How hard it plays. |
| **Velocity var. chance** | 0–100 % | 0 % | The chance the velocity changes. |
| **Velocity range** | ±0–64 | ±20 | How far the velocity can change. |
| **Note** | 14 scale steps down to 21 up | the root | The step's note in the scale (melodic only). |
| **Pitch var. chance** | 0–100 % | 0 % | The chance the note moves (melodic only). |
| **Pitch range** | ±1–7 | ±2 | How many scale steps it can move (melodic only). |
| **Gate length** | 5–100 % | 50 % | The note's length, as a share of the step. |
| **Length var. chance** | 0–100 % | 0 % | The chance the length changes. |
| **Length range** | ±0–50 % | ±20 % | How far the length can change. |
| **Ratchet repeats** | 1x–4x | 1x | Hits in the step when it ratchets. |
| **Ratchet type** | Even, Accel, Decel | Even | How the hits are spaced. Click to step through the three. |
| **Ratchet chance** | 0–100 % | 100 % | The chance it ratchets. |
| **Ratchet var. chance** | 0–100 % | 0 % | The chance the number of hits changes. |
| **Tie to next** | No / Yes | No | Yes: the note is held until the next step starts (a legato note). Click to switch. Overrides the gate length. |
| **Nudge (early ‹ › late)** | −50 % to +50 % of a step | 0 % | Plays the step early (left) or late (right). **Double-click** to set it back to 0 %. |

In drum mode the three pitch rows are left out.

At the bottom:

| Button | What it does |
|---|---|
| **Copy step** | Copies all the settings of this step. |
| **Paste step** | Appears after **Copy step**: puts the copied settings onto the selected step. |
| **Randomize step** | Turns the step on and moves its note chance, velocity, velocity variation, note and pitch variation (melodic), gate length, length variation, ratchets and ratchet chance by the **Dice amount**. |

## Track settings

Click the track bar above the grid to see **TRACK SETTINGS** in the inspector.

| Setting | Choices | Default | What it does |
|---|---|---|---|
| **Drum** / **Melodic** | | Melodic | **Melodic**: each step plays its own note of the scale. **Drum**: every step plays the same note, and the pitch settings and scale are switched off. |
| **MIDI channel** | Channel 1–16 | 1 | The channel the notes go out on. |
| **Base note** (melodic) / **Note** (drum) | any MIDI note | C3 | Melodic: sets the octave the scale starts from. Drum: the note every step plays. Drag up or down on it to change it, a semitone at a time (hold **Shift** for finer control). |
| **Length** | 0–64 steps | Pattern | The track's own length. Click it for a number pad; 0 means "use the pattern's length". |
| **Clock division** | 1/32, 1/16T, 1/16, 1/8T, 1/8, 1/4 | 1/16 | How long each step is. T is a triplet. |
| **Direction** | Forward, Backward, Pendulum, Random | Forward | The order the steps play in. **Pendulum** goes to the end and back without repeating the end steps. **Random** picks a step at random each time. |
| **Swing** | Pattern swing, 50–75 % | Pattern | The track's own swing, or the pattern's. |
| **Scale** | Pattern scale, or any of the 15 scales | Pattern | The track's own scale type. The root (and the notes of a Custom scale) stay the pattern's. Shows **— (drum)** in drum mode. |
| **Learn note** | | | Click it (it says **Play a note…**), then play a note on your keyboard into Oddstep One: that note becomes the base note. Click again to cancel. |

**SET ALL STEPS** sets one value on every step of the track (up to its length): **Note chance**, **Velocity**,
**Velocity var. chance**, **Pitch var. chance** (melodic), **Gate length**, **Length var. chance**, **Ratchet
chance** and **Nudge**. A slider shows **mixed** when the steps don't all have the same value.

At the bottom:

| Button | What it does |
|---|---|
| **Init track** | The track back to a new instance's values: steps cleared, the pattern's length, swing and scale, 1/16, Forward, every lane switched on, unmuted. It keeps its drum/melodic setting, MIDI channel and note. **Undo** brings it back. |
| **Randomize track** | Randomizes every lane by the **Dice amount**, including which steps are on (and, when melodic, the notes). |

Oddstep One shows note names with middle C (MIDI note 60) as C3, as Logic and Ableton Live do.

## Scale

Click the scale button in the header (**C Natural minor** to start with) to open the scale picker. Click **Done**, or
anywhere outside the picker, to close it.

| Part | What it does |
|---|---|
| **Root** | The key: **C** to **B**. |
| **Scale** | **Major**, **Natural minor**, **Harmonic minor**, **Melodic minor**, **Dorian**, **Phrygian**, **Lydian**, **Mixolydian**, **Locrian**, **Major pentatonic**, **Minor pentatonic**, **Blues**, **Whole tone**, **Chromatic** or **Custom**. |
| **Notes in scale** | The twelve notes from the root up; the ones in the scale are red. Click a note to add it to the scale or take it out: the scale becomes **Custom**. The root always stays in. Choosing **Custom** from the list starts from the notes of the scale you had. |
| **Apply a change** | **Next bar** (the default): a change made while the song plays waits for the start of the next bar, so the line changes key on the beat. **Instantly**: it changes straight away. |

The notes of the Pitch lane are counted in scale steps, so changing the scale keeps the shape of your line and moves it
into the new scale. In drum mode the scale is ignored.

## Dice and randomizing

Oddstep One has dice at four sizes. All of them use the **Dice amount** (10–100 %, default 40 %): low amounts move
values a little from where they are, 100 % rolls them anywhere. Every roll can be taken back with **Undo**.

| Dice | Where | What it changes |
|---|---|---|
| Lane dice | Left of each lane | That lane, on the steps that are on. The Note chance lane's dice also picks which steps are on. |
| **Randomize step** | Step inspector | The selected step (and turns it on). |
| **Randomize track** | Track settings | Every lane, including which steps are on. |
| Header dice | Header | The whole pattern, the same as **Randomize track**. |

The dice keep ratchets occasional, so a pattern doesn't turn into one long roll. On the Note lane they keep to a
range of one octave down to two octaves up.

If a roll goes too far, use **Undo**. Before you start rolling, click **Freeze**: **Revert** then always takes you
back to that point, however many changes you've made since.

## Seed: same rolls or new ones

Every chance in Oddstep One (note chance, the variations, ratchet chance, Random direction) is decided by the dice, and
the dice follow a **seed**.

- **Seed off** (the default): the dice roll again every time the pattern comes round, so the line keeps changing.
  The rolls are tied to the song position, so playing the same bars of your song again gives the same result.
- **Seed on**: every pass plays the same rolls. You hear one fixed variation, and **Drag MIDI** exports exactly that.
- **Alt-click the header dice** for a new roll: a new seed, a different set of chances, while your steps stay as they
  are. With the seed on, this is how you try another fixed variation.

Each new copy of Oddstep One starts with its own seed.

## Capture and Slip

**Capture** freezes what you're hearing into a loop. Click it while the transport runs and the track keeps looping the
last steps it played (16 to start with; set 2–64 with the menu next to it), with the same dice rolls, so the notes,
pitch moves, velocities and ratchets come back as you heard them. Click **Capture** again to let go.

**Slip** (0–50 %) lets a captured loop drift. After the first time round, each captured step has that chance, each
pass, to play fresh dice instead. At 5–10 % the loop changes slowly; at 50 % it wanders a lot.

The loop belongs to the place in your song where you pressed **Capture**: before that point the pattern plays as
usual. While a loop is captured, **Drag MIDI** starts the clip from that point, so the file holds the loop.

## Drag MIDI

**Drag MIDI** turns the pattern into a MIDI clip you can drop into your DAW (full version only).

1. Pick the clip's length with the menu next to it: **1**, **2**, **4**, **8**, **16** or **32 bars**.
2. Press on **Drag MIDI** and drag it onto a MIDI track in your DAW (or onto the desktop for a MIDI file).

The clip is in 4/4 at the DAW's tempo, on the track's MIDI channel. It starts from the beginning of the song (or from
the Capture point, when a loop is captured) and plays the steps, chances and variations exactly as Oddstep One would
play them there. A muted track exports an empty clip.

To keep exactly the variation you just heard, turn **Seed** on before you drag.

## Clock and transport

- Oddstep One has no clock of its own. It plays while your DAW's transport runs and follows the DAW's tempo and song
  position, counting every track from the start of the song: a 16-step track at 1/16 starts each bar on step 1.
- When you stop the transport, or jump to another place (a loop, a locate), the notes that are playing end.
- A change of tempo in the DAW takes effect straight away.
- MIDI you play into Oddstep One passes through to the instrument, so you can still play it by hand.

## Using Oddstep One in your DAW

Oddstep One makes MIDI, so it goes in front of an instrument. It sends on MIDI channel 1 unless you change it in the
track settings.

### Logic Pro (Audio Unit)

Put Oddstep One in the **MIDI FX** slot of a software instrument track (**MIDI FX > Audio Units > alittlesound >
Oddstep One**). The instrument on that track plays what it sends.

### Ableton Live (VST3)

Live doesn't load Audio Unit MIDI effects, so use the VST3.

1. Load Oddstep One (VST3) on a MIDI track.
2. On the track with your instrument, set **MIDI From** to the Oddstep One track, then to **Oddstep One** in the box
    below.

### Bitwig Studio, Reaper and others (VST3 or CLAP)

- **Bitwig Studio**: put Oddstep One before the instrument in the track's device chain.
- **Reaper**: put Oddstep One in the instrument track's FX chain, before the instrument.
- **Other DAWs**: put Oddstep One on the instrument's track, before the instrument, or send its MIDI output to the
  instrument's track.

### Playing a drum

Switch the track to **Drum** in the track settings and set its **Note** to the drum you want (drag on it, or click
**Learn note** and hit the pad). For a drum rack or kit in Live or Logic, the note names match the pads: middle C is
C3, so a kick on the first pad is usually C1. For a whole kit with a track per drum, use Oddstep, the 16-track
version.

## MIDI

- **MIDI out**: notes on the track's MIDI channel (1–16, default 1), with the step's velocity.
- **MIDI in**: everything you play into Oddstep One passes straight through to the instrument. A note played in is
  also how **Learn note** sets the base note.
- **Automation**: your DAW can automate and record **Pattern Length** (1–64), **Swing** (50–75 %), **Seed Lock** and
  **Mute**. Everything else (the steps, the track settings, the scale, Capture and Slip) is saved with your project but
  isn't automatable.
- Oddstep One doesn't respond to MIDI CCs, and it has no MIDI learn for its controls.
- The editor's state (the row and tab you were looking at, the window size, the Drag MIDI length) is saved with your
  project too.

## Tips

- **A bassline that breathes:** set a few off-beat steps to a note chance of 30–60 % and give the downbeats 100 %.
- **Melodies that wander but stay home:** keep the first step of each beat on the root with no pitch variation, and
  give the steps in between a **Pitch var. chance** of 40 % and a **Range** of ±2.
- **Octave jumps:** draw the same note on most steps and put a few of them 7 scale steps higher (in a seven-note
  scale, that's an octave).
- **Acid slides:** turn on **Tie to next** on a few steps, with a synth set to glide on legato notes.
- **Polyrhythm against the beat:** set the track **Length** to 5, 7 or 12 steps, or the **Clock division** to 1/16T.
- **Same line, new mood:** change the scale from **Natural minor** to **Dorian** or **Phrygian**: the shape stays,
  the colour changes.
- **Pentatonic safety net:** with **Major pentatonic** or **Minor pentatonic**, even heavy dice rarely sound wrong.

## Troubleshooting

**I hear nothing.**
Start your DAW's transport: Oddstep One only plays while it runs. Check that some steps are on, that **Mute** is off,
and that the instrument listens on MIDI channel 1 (or the channel you chose). In Ableton Live, check the instrument
track's **MIDI From** setting, and that its monitoring lets the incoming MIDI through.

**Notes drop out for a moment every 30 seconds.**
That's demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Drag MIDI opens the licence panel.**
Drag MIDI is part of the full version. Enter your licence key.

**Every step plays the same note.**
The track is in drum mode, or the Pitch tab's **Note** lane is switched off (**M**) and no steps have pitch
variation. Switch the track to **Melodic**, or switch the lane back on.

**The Pitch tab says "Pitch (off)".**
The track is in drum mode. Switch it to **Melodic** in the track settings.

**The dragged clip isn't what I just heard.**
With **Seed** off, the dice roll differently on every pass, and the clip holds the passes from the start of the song.
Turn **Seed** on, listen, and drag again.

**A scale change doesn't happen straight away.**
**Apply a change** is set to **Next bar**. Wait for the bar line, or choose **Instantly**.

**Some steps can't be clicked.**
They're past the end of the track's length (grey). Make the pattern or the track longer.

**Oddstep One doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects. Install the VST3 and rescan.

**I can't type in the number pad.**
Some DAWs don't pass the keyboard on to plug-ins. Click the digits on the pad instead.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/oddstep-one/manual/>, with a PDF to
download.

For help with Oddstep One, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Oddstep One is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it
means you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Oddstep One uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Oddstep One's "controlled chance" features were inspired by a discontinued Eurorack
sequencer; it is not made, approved or supported by that module's makers, and uses none of its firmware, manual text
or panel design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
