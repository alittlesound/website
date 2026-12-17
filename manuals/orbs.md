# Orbs 1.3.1

*User manual · alittlesound studios*

![The Orbs editor](images/Orbs.png)

Orbs is a random melody and rhythm generator for MIDI. It plays three voices from random gates and random pitches, in
time with your song, and its déjà vu control turns the randomness into loops that repeat, shuffle or slowly change.
Use it for generative melodies, shifting basslines, random percussion patterns or slow random modulation. Orbs is
based on the open-source code of a Eurorack random sampler module.

## At a glance

- **MIDI effect**: it makes MIDI for an instrument and doesn't make sound itself.
- **Formats**: VST3, Audio Unit (MIDI FX) and CLAP on the Mac; VST3 and CLAP on Windows.
- **T section (rhythm)**: three gates, t1, t2 and t3. t2 is a steady clock; t1 and t3 fire at random, following one
  of seven models.
- **X section (pitch)**: three random voltages, X1, X2 and X3, shaped by **X SPREAD**, **X BIAS** and **X STEPS**.
- **Déjà vu**: loops of 1 to 16 steps, separately for the rhythm and the pitches, with a lock.
- **Y**: a fourth, slower random voltage, sent as a controller, pitch bend or aftertouch.
- **Three voices**, each playing notes, or sending a controller on its gate or continuously.
- **Quantizer** with 23 scales and a root, a **note range**, and random **velocity**.
- **Clock**: the DAW's tempo (1/4 to 1/32, dotted or triplet) or free running.
- **Eight LFOs** on the T and X knobs and on déjà vu.

## Installing

Orbs runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Orbs-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Orbs.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Orbs.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Orbs.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Orbs doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Orbs-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Orbs.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Orbs.clap` | `C:\Program Files\Common Files\CLAP` |

    `Orbs.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Orbs is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Orbs in your DAW](#using-orbs-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Orbs is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO** badge
shows under **RANDOM SAMPLER** on the **ORBS** name plate at the bottom left of the editor, and for 2 seconds every
30 seconds no new notes start, and the notes that are playing end.

### Entering your key

1. Buy Orbs on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop that
    handles the payment), and it is also in your Polar account.
2. In the editor, click the **ORBS** name plate at the bottom left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Orbs checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and the
    demo limits end, in every copy of Orbs in your projects.

After that, Orbs works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Orbs to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Orbs key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Orbs in front of an instrument (see [Using Orbs in your DAW](#using-orbs-in-your-daw)). The three voices
    play on MIDI channels 1, 2 and 3: an instrument that listens on all channels plays all of them.
2. Press play in your DAW. Orbs plays random notes from C2 to C4 in C major, in time with the song.
3. To hear one line at a time, **MUTE** two of the voices. Voice 2 plays on t2, the steady clock; voices 1 and 3 play
    on the random gates t1 and t3.
4. Turn **X SPREAD** and **X BIAS** to change which notes come up most, and **T BIAS** to change how t1 and t3 share
    the beats.
5. Turn **DÉJÀ VU** to the middle and set **T DÉJÀ VU** and **X DÉJÀ VU** to **ON**: the rhythm and the notes now
    repeat as a loop of **LENGTH** steps. Turn it a little left or right and the loop starts to change.
6. When you like a loop, set the switches to **LOCK** to keep it exactly.
7. Pick another scale and root under **QUANTIZE**, and widen the **NOTE RANGE**.

## The panel

The panel reads from top left to bottom right. Hover over most controls to see a short tooltip.

### Top bar

| Control | What it does |
|---|---|
| **WINDOW** 75% / 100% / 150% / 200% | The size of the editor. The size is saved with your project. |
| **Randomize all** | New settings for **T RATE** (kept near the clock, ×2/3 to ×3/2), **T BIAS**, **T JITTER** (usually left at 0), the **T · MODEL**, **X SPREAD**, **X BIAS**, **X STEPS** (kept at or right of the middle, so most notes stay in the scale), the X mode, the scale, **DÉJÀ VU**, **LENGTH**, the **GATES** knobs, Y's **SPREAD** and **BIAS**, and all eight LFOs. The clock, the T and X **RANGE**, the déjà vu switches, the root and everything under **MIDI OUT** stay as they are. |

### DÉJÀ VU

Déjà vu turns the random stream into loops: Orbs remembers what it played and plays it back.

| Control | Range | Default | What it does |
|---|---|---|---|
| **DÉJÀ VU** | 0-100 % | 50 % | Left: always new random values. Middle: an exact loop. Right: the loop's values played back in a shuffled order. In between, the loop changes now and then. |
| **LENGTH** | 1-16 steps | 5 steps | How long the loop is. |
| **T DÉJÀ VU** | **OFF** (default), **ON**, **LOCK** | | Déjà vu for the rhythm (the t gates). |
| **X DÉJÀ VU** | **OFF** (default), **ON**, **LOCK** | | Déjà vu for the pitches (the X voltages). |

**OFF**: that part is always new. **ON**: it follows the **DÉJÀ VU** knob. **LOCK**: it replays the loop exactly.
You can loop the rhythm and let the notes run free, or the other way round.

### CLOCK

| Choice | What it does |
|---|---|
| **DAW** (default) | The DAW's clock drives the T section while the song plays. **DAW CLOCK** picks it: one pulse per **1/4**, **1/8**, **1/16** (default), **1/32**, dotted **1/4.**, **1/8.**, **1/16.**, or triplet **1/4T**, **1/8T**, **1/16T**, **1/32T**. **T RATE** then picks a ratio of it. Orbs plays only while the DAW plays, and stops when it stops. |
| **FREE** | Orbs' own clock: **T RATE** sets the speed in Hz. It runs even while the DAW is stopped. |

When you press play or jump to another place in the song, Orbs locks to the clock afresh.

### The name plate

The **ORBS · RANDOM SAMPLER** plate at the bottom left. Click it to open the licence panel (see
[Licence key and demo mode](#licence-key-and-demo-mode)).

### T RATE, T BIAS and T JITTER (rhythm)

All three go from 0 to 100 %. A line under each name says what it does with the current settings. When LFOs move a
knob, the knob shows a faint band for how far they reach and a dot for where they push it now, and small numbered
squares under it show which LFOs are aimed there.

| Knob | Default | What it does |
|---|---|---|
| **T RATE** | 50 % | How often the t gates can fire. With the **DAW** clock it picks a ratio of the **DAW CLOCK**, shown as "×1 of 1/16": ×1/4, ×1/3, ×1/2, ×2/3, ×1, ×3/2, ×2, ×3 or ×4 (with **RANGE** at **1×**). With **FREE**, the speed of t2 in Hz (default 2 Hz). |
| **T BIAS** | 50 % | Its job follows the **T · MODEL** (below). |
| **T JITTER** | 0 % | Steady timing at 0 %; turn it up for looser, more human timing. |

### T · MODEL and RANGE

The model decides how t1 and t3 share the beats. t2 always ticks steadily.

| Model | What **T BIAS** does |
|---|---|
| **COIN TOSS** (default) | Which one fires on each beat: towards t1 on the left, towards t3 on the right. |
| **CLUSTERS** | Towards faster rhythms on t1 (left) or on t3 (right). |
| **DRUMS** | Drum-like patterns: one pattern in the middle, more variations towards the ends. |
| **INDEP.** (Independent) | t1 and t3 fire independently: fewer hits on the left, more on the right. |
| **DIVIDER** | Fixed divisions of the clock instead of random hits: **T BIAS** picks the division. |
| **3 STATES** (Three states) | Each beat is t1, t3 or a rest: t1 on the left, rests in the middle, t3 on the right. |
| **MARKOV** | Random on the left, more and more repeating patterns to the right. |

**RANGE** (**1/4×**, **1×** (default), **4×**) makes the T section four times slower or faster. With the **DAW**
clock, **1/4×** gives ratios from ×1/16 to ×1, and **4×** from ×1 to ×16.

### X SPREAD, X BIAS and X STEPS (pitch)

| Knob | Default | What it does |
|---|---|---|
| **X SPREAD** | 50 % | How far the notes spread out. Low: notes stay close to the most likely note. High: they reach the whole range. |
| **X BIAS** | 50 % | Which notes come up more often: lower on the left, higher on the right. |
| **X STEPS** | 70 % | Left of the middle: smooth, gliding voltages. The middle: notes of the scale. Right: only the scale's main notes. **X STEPS** pulls X towards the scale set under **QUANTIZE**. |

### X · VOLTAGES

| Control | Choices | What it does |
|---|---|---|
| Mode | **IDENTICAL** (default), **BUMP**, **TILT** | How **X SPREAD**, **X BIAS** and **X STEPS** act on X1, X2 and X3. **IDENTICAL**: all three alike. **BUMP**: X2 as set, X1 and X3 the opposite way. **TILT**: X3 as set, X1 the opposite way, X2 in between. The lines under the X knobs change to match. |
| **RANGE** | **2 OCT** (default), **5 OCT**, **±5** | How wide the pitches go: two or five octaves up from the root, or ten octaves (five each way). The notes then fold into the **NOTE RANGE** (below). |
| **SCALE** | | Shows the root and scale. You set them under **QUANTIZE**, under **MIDI OUT**. |

### GATES

| Knob | Range | Default | What it does |
|---|---|---|---|
| **LENGTH** | 0-100 % | 50 % | How long the t gates stay open, and so how long the notes last. |
| **RANDOM** | 0-100 % | 0 % | How much the gate length varies at random from note to note. |

### Y · SLOW VOLTAGE

A fourth random voltage on a slower clock. It plays no notes: send it as a controller under **MIDI OUT**
(**Y SENDS**).

| Knob | Range | Default | What it does |
|---|---|---|---|
| **SPREAD** | 0-100 % | 50 % | How far Y's values spread. |
| **BIAS** | 0-100 % | 50 % | Lower or higher values more often. |
| **STEPS** | 0-100 % | 0 % | From smooth glides between values (left) to stepped values (right). |
| **DIVIDER** | 1/64 to 1/1 | 1/8 | How often Y takes a new value: once every 64, 48, 32, 24, 16, 12, 8, 6, 4, 3 or 2 ticks of the clock, or on every tick (1/1). |

### X NOW

A curve showing the odds that **X SPREAD** and **X BIAS** set across X's range (where the notes are most likely to
land), with a dot for each of X1, X2 and X3 where they are now, in the voices' colours.

### MIDI OUT: the voices

Each voice opens on its t gate and sends its X as a note or as a controller. **VOICE 1**, **VOICE 2** and **VOICE 3**
each have:

| Control | Choices | What it does |
|---|---|---|
| **MUTE** | on / off | Silences the voice. Its gates still count for **EVERY**. A note it is playing ends. |
| Channel | **Ch 1** to **Ch 16** | The voice's MIDI channel. Defaults: 1, 2 and 3. |
| **OUTPUT** | **NOTE** (default), **CC GATE**, **CC CONT** | **NOTE**: a note at X's pitch when the gate opens, ending when the gate closes. **CC GATE**: X as a controller value (0-127 over X's range) each time the gate opens. **CC CONT**: X as a controller all the time, as it moves, without waiting for gates. |
| **GATE** | **t1**, **t2**, **t3**, **OFF** | The t gate that plays this voice. Defaults: t1, t2 and t3. t2 is the steady clock. Not shown with **CC CONT**. |
| **PITCH** (**VALUE** for CC) | **X1**, **X2**, **X3** | The X voltage that sets the note, or the controller value. Defaults: X1, X2 and X3. |
| **EVERY** | **1st gate** to **8th gate** | Plays only every Nth time the gate opens. The first gate after the DAW starts always plays. Default: every gate. Not shown with **CC CONT**. |
| **QUANTIZED** / **NOT QUANTIZED** | on / off | Shown for **NOTE**. On (default): notes land on the **QUANTIZE** scale. Off: notes as X plays them. An arrow shows a quantized voice going into **QUANTIZE**. |
| **CC NO.** | 0-119 | Shown for **CC GATE** and **CC CONT**: the controller number. Defaults: 1 (mod wheel), 74 (cutoff) and 71 (resonance). Drag up or down (hold **Shift** for slower), or click for a number pad. The usual name of common controllers is shown next to it. CCs are never quantized. |

With **CC CONT**, the **GATE** and **EVERY** rows give way to:

| Control | Range | What it does |
|---|---|---|
| **SLEW** | off to 2 s | How slowly the controller follows X. Default off. Drag (hold **Shift** for fine moves); double-click to switch it off. The ▲ mark shows the glide the original module would give with **X STEPS** fully left, at the tempo now (about 0.6 of X's clock period); the text next to **MODULE** gives it in ms. |
| **MODULE** | on / off | Glides the controller the way the original module's X glides with **X STEPS** fully left: its own glide, timed by its X's clock, so it follows the tempo, **T RATE** and (for X1 and X3) the t1 and t3 gates. Keep **X STEPS** at the middle or right with it, or it glides twice. Dragging **SLEW** switches **MODULE** off. |

With **CC CONT** and **X STEPS** left of the middle, the controller glides as X does; at or right of the middle it
steps.

### QUANTIZE

Under the voices: the root and the scale for every quantized voice. **X STEPS** pulls X towards the same scale.

- **Keys**: click one of the twelve keys to make it the root (dark, marked **ROOT**). The scale's notes are outlined.
  Default **C**. X's range starts on the root.
- **Scale** menu: default **Major**. The 23 scales are: Major, Minor, Pentatonic, Pelog, Raag Bhairav That, Raag
  Shri (the original module's six), Dorian, Phrygian, Lydian, Mixolydian, Locrian, Harmonic minor, Melodic minor,
  Minor pentatonic, Blues, Whole tone, Diminished, Chromatic, Hirajoshi, In, Hungarian minor, Phrygian dominant and
  Arabic.

### NOTE RANGE, VELOCITY and Y SENDS

| Control | Range | What it does |
|---|---|---|
| **NOTE RANGE** | 0-127, at least an octave wide | The notes Orbs plays. Notes below the low end go up by octaves; notes above the high end drop by octaves. Default **C2 · 48** to **C4 · 72**. Drag either end (hold **Shift** for fine moves); double-click to go back to C2 to C4. Notes are named as in Logic and Live: 60 = C3. |
| **VELOCITY** | 1-127 | The base velocity. Default 100. |
| **CHANCE** | 0-100 % | How often a note gets a random velocity instead of the base. Default 0 %. |
| **AMOUNT** | ±0 to ±127 | How far a random velocity can be from the base, up or down. Default ±20. |
| **Y SENDS** | **Off**, **CC**, **Pitch bend**, **Aftertouch** | What Y sends. Default **Off**. With **CC**, a number box appears (CC 0-119, starting at 1, the mod wheel): drag it or click it for a number pad. Y uses the whole range: 0-127, or the full pitch bend. |
| Y channel | **Ch 1** to **Ch 16** | Y's MIDI channel. Default **Ch 1**. |

Notes last as long as the gates (**GATES LENGTH**).

### Number pad

Clicking a CC number box opens a number pad. Click its buttons with the mouse: some hosts (Logic Pro, for example)
keep the computer keyboard for themselves while a MIDI effect is open. Where the host passes keys on, you can type
too. **OK** (or **Return**) sets the number, **DEL** deletes a digit, and a click outside the pad (or **Esc**)
cancels. Knobs: drag up or down, hold **Shift** for fine changes, double-click for the default.

## The LFOs

Click **LFOs** at the bottom left to open or close the LFO drawer. Whether it is open is saved with your project.

### The drawer bar

- **LFOs** button: opens and closes the drawer.
- The bar shows one name per knob that has LFOs aimed at it, with the numbers of those LFOs, and how many of the
  eight are in use. **Click a name** to switch all the LFOs aimed at that knob off, and click again to switch them
  back on. Their settings are kept; switched off, the name and numbers turn grey (also under the knob).
- **Randomize LFOs**: new random settings for all eight LFOs, at moderate amounts. Most go to the X knobs and
  **T BIAS**; fewer to **T RATE** and **DÉJÀ VU**, which change the feel the most.

### Each LFO

| Control | Range | What it does |
|---|---|---|
| Dice button (top right) | | New random settings for this LFO alone. |
| Destination | **None** (default), **T Rate**, **T Bias**, **T Jitter**, **Déjà vu**, **X Spread**, **X Bias**, **X Steps** | The knob the LFO moves. |
| Shape buttons | **Sine** (default), **Triangle**, **Square**, **Saw**, **S&H** | The wave. **S&H** (sample and hold) jumps to a new random value each cycle. A dot rides the chosen shape to show where the LFO is now. |
| **FREE** / **SYNC** | | **FREE** (default): the speed in Hz. **SYNC**: the speed as a note length, locked to the song while it plays. |
| **SPEED** (FREE) | 0.02-30 Hz | How fast it cycles. Default 0.77 Hz. |
| **DIVISION** (SYNC) | 8 bars to 1/32 | One cycle per 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T or 1/32. Default 1/4. |
| **AMOUNT** | 0-100 % | How far it moves its knob. Default 50 %. |

How the LFOs work:

- An LFO adds to its knob's position, up and down. At 100 % it can sweep the whole knob each way. The knobs have no
  separate depth control: the LFO's **AMOUNT** is the depth.
- **Several LFOs** can be aimed at the same knob: their movements add up.
- The LFOs move the seven knobs listed above, not each other, and they run at control speed (there is no audio-rate
  mode).
- **SYNC** LFOs lock to the song position while the DAW plays with the **DAW** clock. With the **FREE** clock they
  run at the song's tempo without locking to the bar.

## Using Orbs in your DAW

Orbs plays its notes into the instrument after it. Whatever you play on the track passes through Orbs to the
instrument as well.

The three voices use MIDI channels 1, 2 and 3 to start with. An instrument that listens on all channels plays all
three; give a multi-timbral instrument a sound per channel to hear them apart, or set all three voices to the channel
your instrument listens on.

### Logic Pro

1. On a software instrument track, click the **MIDI FX** slot above the instrument and choose
    **Audio Units > alittlesound > Orbs**.
2. Press play.

Its notes go only to that track's instrument (and to any MIDI FX after it in the slots below). Notes you play on that
track pass through.

### Ableton Live

Use the VST3 version: Live doesn't load Audio Unit MIDI effects, so the AU version doesn't appear there.

1. Load Orbs (VST3) on a MIDI track of its own.
2. On the track with your instrument, set **MIDI From** to Orbs' track, and in the second menu choose **Orbs**.
3. Set the instrument track's **Monitor** to **In** (or arm it), and press play.

Only the tracks you route that way receive its notes. You can route several instrument tracks from the same Orbs
track, for example one per voice, each listening on its own channel.

### Bitwig Studio, Reaper and others

In DAWs that host MIDI effects on an instrument track, put Orbs (VST3 or CLAP) **before** the instrument on the same
track. Notes you play on that track pass through.

### Chaining with Ebb

Orbs' notes can fire Ebb, the alittlesound slope generator, so that every random note also opens an envelope:

- **Logic Pro**: put Orbs in the MIDI FX slot above Ebb, on the same instrument track.
- **Bitwig, Reaper and others**: put Orbs before Ebb, and Ebb before the instrument.
- **Ableton Live**: set the Orbs track's **MIDI To** to Ebb's track.

Set Ebb's **TRIG** (or **CLOCK**) to **NOTES**. Orbs' notes still reach the instrument through Ebb.

## MIDI

### What goes in

- Everything that comes in passes through to the instrument unchanged. Orbs doesn't use incoming notes or
  controllers, and it has no MIDI learn of its own.

### What comes out

- **Notes** from the voices set to **NOTE**, each on its own channel, with the velocity set under **VELOCITY**.
- **Controllers** from the voices set to **CC GATE** or **CC CONT** (CC 0-119, 0-127 over X's range).
- **Y**, if **Y SENDS** isn't **Off**: a controller, pitch bend or aftertouch (channel pressure) on Y's channel.
- **CC CONT** and Y are sent only when their value changes, at most every 4 ms.
- If two voices play the same note on the same channel, Orbs ends the first before starting the second, so the
  instrument never gets a stuck note.
- When the DAW stops (with the **DAW** clock), Orbs ends its notes and stops. Muting a voice, changing its gate or
  switching between note and CC ends its note too.

### Automation

Every knob and switch on the panel is a plug-in parameter, so you can automate it in your DAW.

## Tips

- **Bass and lead from one Orbs**: voice 2 on t2 (steady), **QUANTIZED**, a low channel for bass; voice 1 on t1 for a
  sparser lead on another channel. Use **EVERY** on the bass to play only every 2nd or 4th beat.
- **Random drums**: choose the **DRUMS** model, set all voices to **NOTE** with **QUANTIZED** off, and send them to a
  drum instrument with a narrow **NOTE RANGE** over its drum notes.
- **A phrase you can keep**: **T DÉJÀ VU** and **X DÉJÀ VU** on **ON**, **DÉJÀ VU** in the middle, **LENGTH** 8 or
  16. When it sounds right, switch both to **LOCK**.
- **Slowly evolving loops**: **DÉJÀ VU** just right or left of the middle: the loop mostly repeats, but changes a
  note now and then.
- **Random filter moves**: set **Y SENDS** to **CC** and the CC number of your synth's cutoff, **DIVIDER** to 1/16
  and **STEPS** at 0 for slow, smooth sweeps.
- **Smooth modulation from X**: a voice on **CC CONT** with **X STEPS** left of the middle, or **MODULE** on, gives a
  gliding random controller in time with the song.
- **Human feel**: a little **T JITTER**, **GATES RANDOM** and velocity **CHANCE**.

## Troubleshooting

**Orbs doesn't play anything.**
With **CLOCK** on **DAW**, Orbs only plays while the DAW is playing: press play. Check that the instrument is after
Orbs (Logic: Orbs in the instrument track's MIDI FX slot; Live: the instrument track's **MIDI From** set to Orbs and
**Monitor** on **In**), and that the voices aren't muted or set to **OFF** under **GATE**.

**I only hear one voice.**
The voices play on channels 1, 2 and 3. If your instrument listens on one channel only, set all three voices to that
channel, or use an instrument that listens on all channels.

**The notes are all in a narrow range.**
**NOTE RANGE** folds every note into its range (C2 to C4 by default). Widen it, and set **X · VOLTAGES RANGE** to
**5 OCT** or **±5**.

**Notes are outside my key.**
Check that the voice is **QUANTIZED** and that the root and scale under **QUANTIZE** are right. **X STEPS** at or
right of the middle also keeps X closer to the scale.

**Y does nothing.**
**Y SENDS** is **Off** to start with. Choose **CC**, **Pitch bend** or **Aftertouch**.

**Orbs doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects. Install the VST3 version and rescan.

**I can't type into the number boxes in Logic.**
Logic keeps the keyboard for its key commands while a MIDI effect is open. Click the pad's buttons with the mouse.

**Notes stop for a moment every 30 seconds.**
That's the demo. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/orbs/manual/>, with a PDF to
download.

For help with Orbs, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Orbs is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means you
accept the end user licence agreement that comes with it (`LICENSE` in the download).

Orbs uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Orbs is an independent project, based on the open-source code of a Eurorack random
sampler module: it is not made, approved or supported by the module's maker, and its panel is its own design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
