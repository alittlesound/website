# Ebb 1.1.1

*User manual · alittlesound studios*

![The Ebb editor](images/Ebb.png)

Ebb is a slope generator for MIDI. It makes envelopes and LFOs, locked to your song or fired by notes, and sends
them from four outputs to the instrument on its track as controllers (CC), pitch bend, aftertouch or notes. Use it to
sweep a filter in time with the beat, open a sound each time a note comes in, wobble the pitch, or play rhythmic notes
from the shape of a wave. Ebb is based on the open-source code of a Eurorack tidal modulator module.

## At a glance

- **MIDI effect**: it makes MIDI for an instrument and doesn't make sound itself.
- **Formats**: VST3, Audio Unit (MIDI FX) and CLAP on the Mac; VST3 and CLAP on Windows.
- **Five knobs** as on the module: **FREQUENCY**, **SHAPE**, **SLOPE**, **SMOOTHNESS** and **SHIFT**.
- **Three ramp modes**: **AD** (attack, decay), **LOOP** (cycles like an LFO) and **AR** (attack, hold, release).
- **Four output modes**: **GATES**, **AMPLITUDE**, **PHASE** and **FREQUENCY**, which decide what the four outputs
  carry.
- **Clock**: the DAW's tempo (1/4 to 1/32, dotted or triplet), notes, or free running.
- **Trig**: notes fire the slopes; a held note holds an AR slope at the top.
- **Four MIDI outputs**, each sending a CC (0-119), pitch bend, aftertouch or a note, over a range you set.
- **Scale** for the note outputs (23 scales) and a **note dice**.
- **Eight LFOs** on the knobs and on each output's note.
- **Live display** of the last two seconds of every output.

## Installing

Ebb runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Ebb-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Ebb.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Ebb.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Ebb.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Ebb doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Ebb-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Ebb.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Ebb.clap` | `C:\Program Files\Common Files\CLAP` |

    `Ebb.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Ebb is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Ebb in your DAW](#using-ebb-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Ebb is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO** badge
shows to the right of the **EBB** name, in the name plate at the bottom left, and for 2 seconds every 30 seconds no
new notes start, and the notes that are playing end.

### Entering your key

1. Buy Ebb on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop that
    handles the payment), and it is also in your Polar account.
2. In the editor, click the **EBB** name plate at the bottom left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Ebb checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and the demo
    limits end, in every copy of Ebb in your projects.

After that, Ebb works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Ebb to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Ebb key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Ebb in front of a synth that you know well (see [Using Ebb in your DAW](#using-ebb-in-your-daw)).
2. Look up which MIDI CC your synth's filter cutoff listens to, or MIDI-learn the cutoff knob in the synth. Ebb's
    **OUT 1** sends **CC 16** to start with.
3. Press play in your DAW. With the default settings (**CLOCK** on **DAW**, **RAMP** on **LOOP**, **FREQUENCY** at
    **×1 of 1/4**), Ebb makes one slow wave per beat. Watch it in **OUTPUTS NOW**.
4. Turn **SHIFT** fully right: in **GATES** mode it sets the level of out 1, and at 75 % (the default) it only moves
    halfway.
5. Turn **SHAPE**, **SLOPE** and **SMOOTHNESS** to change the wave: rounder or more bumpy, quick rise or quick fall,
    smooth or folded.
6. Turn **FREQUENCY** to make the wave cycle twice per beat (**×2**), once per bar (**×1/4**) and so on.
7. Try **ALL NOTE**: each output now plays a note while its wave is high. Pick the notes and a scale, and you have a
    rhythmic pattern straight from the slopes.

## The panel

The panel reads from top left to bottom right. Hover over most controls to see a short tooltip.

### Top bar

| Control | What it does |
|---|---|
| **WINDOW** 75% / 100% / 150% / 200% | The size of the editor. The size is saved with your project. |
| **Randomize all** | New settings for **FREQUENCY** (a musical ratio of the clock, ×1/4 to ×4), **SHAPE**, **SLOPE**, **SMOOTHNESS**, **SHIFT** (kept away from the middle, where out 1 would be silent in GATES mode), **RAMP**, the **OUTPUTS** mode and all eight LFOs. The clock, **TRIG**, **RANGE** and everything under **MIDI OUT** stay as they are. |

### CLOCK

**CLOCK** decides what sets Ebb's speed.

| Choice | What it does |
|---|---|
| **DAW** (default) | Ebb follows your song. **ONE PULSE PER** picks the clock it follows: **1/4** (default), **1/8**, **1/16**, **1/32**, dotted **1/4.**, **1/8.**, **1/16.**, or triplet **1/4T**, **1/8T**, **1/16T**, **1/32T**. **FREQUENCY** then picks a ratio of this clock. Ebb runs only while the DAW plays, and stops when it stops. |
| **NOTES** | Each note that reaches Ebb is one clock pulse. **NOTES FROM** picks the MIDI channel: **Any** (default) or **Ch 1** to **Ch 16**. **FREQUENCY** picks a ratio of the notes' speed. Ebb runs whether or not the DAW is playing. |
| **FREE** | Nothing clocks Ebb: **FREQUENCY** sets the speed in Hz or seconds, and **RANGE** sets how slow or fast that is. Ebb runs even while the DAW is stopped. |

When a clock has just come in (you press play, jump to another place in the song, or the first note arrives in
**NOTES** mode), Ebb needs a few pulses to learn it. Meanwhile the slope runs freely at the **FREQUENCY** setting
instead of standing still, then locks to the clock.

In **NOTES** mode a note counts as "high" for as long as it is held, so notes that overlap make one long pulse. Leave a
small gap between the notes you use as a clock.

### TRIG

**TRIG** lets notes fire the slopes.

| Choice | What it does |
|---|---|
| **OFF** (default) | Nothing fires the slopes. In **LOOP** they cycle on their own. With a clock running (**DAW** while playing, or **NOTES**), **AD** and **AR** follow the clock too: one slope per cycle. With **FREE** and **TRIG** off, **AD** and **AR** stay still. |
| **NOTES** | Every note on the channel you pick under **NOTES FROM** (**Any**, or **Ch 1** to **Ch 16**) fires a slope. In **AR**, holding the note holds the slope at the top. In **LOOP**, a note restarts the cycle. The clock then only sets the speed. |

Notes from any track routed to Ebb work, and every note passes through to the instrument as well.

### The name plate

The **EBB · SLOPE GENERATOR** plate at the bottom left. Click it to open the licence panel (see
[Licence key and demo mode](#licence-key-and-demo-mode)).

### The five knobs

All five knobs go from 0 to 100 %. A line under each name says which way does what. When LFOs move a knob, the knob
shows a faint band for how far they reach and a dot for where they push it now, and small numbered squares under it
show which LFOs are aimed there.

| Knob | Range | Default | What it does |
|---|---|---|---|
| **FREQUENCY** | see below | 50 % | The speed of the slope. With the **DAW** or **NOTES** clock it picks a ratio of the clock, shown as "×1 of 1/4" or "×1 of the notes": ×1/16, ×1/8, ×1/6, ×1/4, ×1/3, ×1/2, ×2/3, ×3/4, ×4/5, ×1, ×5/4, ×4/3, ×3/2, ×2, ×3, ×4, ×6, ×8 or ×16. With **FREE**, slower to the left and faster to the right, shown in Hz (or in seconds for very slow settings). |
| **SHAPE** | 0-100 % | 50 % | The curve of the rise and fall: from curved shapes on the left to bumpy shapes on the right. |
| **SLOPE** | 0-100 % | 50 % | The balance between rise and fall: to the left a fast rise and slow fall, to the right a slow rise and fast fall. In the middle they take the same time. |
| **SMOOTHNESS** | 0-100 % | 50 % | Left of the middle smooths the slope; right of the middle folds it, adding extra wiggles (wavefolding). |
| **SHIFT** | 0-100 % | 75 % | Its job follows the **OUTPUTS** mode: the level of out 1 (**GATES**), which output gets the slope (**AMPLITUDE**), the phase between the outputs (**PHASE**), or the speed ratios between the outputs (**FREQUENCY**). The line under the name always says which. |

Hold **Shift** while dragging a knob for fine changes. Double-click a knob to return it to its default.

### OUTPUTS NOW

Four lanes, one per output, drawing the last two seconds of what each output sends (in the output's colour). It is
the quickest way to see what the knobs are doing.

### RAMP and RANGE

| Control | Choices | What it does |
|---|---|---|
| **RAMP** | **AD**, **LOOP** (default), **AR** | **AD**: a trig plays an attack, then a decay. **LOOP**: the slope cycles on its own, like an LFO. **AR**: attack, hold at the top while the note is held, then release. The line under the buttons repeats this. |
| **RANGE** | **SLOW**, **MEDIUM** (default) | How slow or fast **FREQUENCY** goes with the **FREE** clock: **SLOW** reaches cycles of minutes, **MEDIUM** up to about 30 cycles a second (32 Hz), as the caption under the **RANGE** buttons says ("minutes ‹ › about 30 per second"). It matters only with the **FREE** clock (and for the few pulses while Ebb learns a new clock). |

### OUTPUTS

The **OUTPUTS** mode decides what the four outputs carry. The text under the buttons, and at the top of each output
lane under **MIDI OUT**, changes with it.

| Mode | Out 1 | Out 2 | Out 3 | Out 4 | **SHIFT** sets |
|---|---|---|---|---|---|
| **GATES** (default) | the slope × level | the slope, as it is | end of attack: a gate | end of release: a gate | the level of out 1 (below 50 % it is turned upside down) |
| **AMPLITUDE** | the slope when **SHIFT** is at 1 | … at 2 | … at 3 | … at 4 | which output gets the slope: turning it moves the slope from output to output |
| **PHASE** | the slope | shifted | shifted more | shifted most | the phase offset between the four copies |
| **FREQUENCY** | at **FREQUENCY** | at a second ratio | at a third ratio | at a fourth ratio | the speed ratios of the four slopes |

The end-of-attack and end-of-release gates in **GATES** mode are on/off signals: as a CC they jump between the two
ends of the output's range, and as a note they play a short note each time.

### MIDI OUT

Everything Ebb sends goes to the instrument on its track, on **MIDI channel 1**.

| Control | What it does |
|---|---|
| **ALL CC** | Switches all four outputs to controllers. An output already sending a CC keeps its number; the others go to CC 16, 17, 18 and 19. It is lit while all four send CCs. |
| **ALL NOTE** | Switches all four outputs to notes. It is lit while all four send notes. |
| **SCALE** | The root (**C** to **B**, default **C**) and scale (default **Major**) for the note outputs. Outputs with **IN SCALE** on snap their note to it, their LFOs step through it, and the note dice rolls in it. |
| **NOTE DICE** range | The range the note dice rolls in, over a small keyboard. Drag either end (hold **Shift** for fine moves). Double-click: back to **C2 · 48** to **C4 · 72**, the default. |
| Dice button | Rolls a new note for every output: notes of the scale inside the range, all four different when the range has enough notes. |

The 23 scales are: Major, Minor, Pentatonic, Pelog, Raag Bhairav That, Raag Shri, Dorian, Phrygian, Lydian,
Mixolydian, Locrian, Harmonic minor, Melodic minor, Minor pentatonic, Blues, Whole tone, Diminished, Chromatic,
Hirajoshi, In, Hungarian minor, Phrygian dominant and Arabic.

### OUT 1 to OUT 4

Each output has its own lane, in its own colour, with a small picture of its last two seconds and a line saying what
it carries in the current **OUTPUTS** mode.

| Control | Range | What it does |
|---|---|---|
| **SENDS** | **Pitch bend**, **Aftertouch**, **Note**, **CC** | What this output sends. Defaults: **CC** on all four. |
| CC number box | 0-119 | Shown when **SENDS** is **CC**. Defaults: CC 16, 17, 18 and 19 for outs 1 to 4. Drag up or down (hold **Shift** for slower), or click it for a number pad. The pad shows the usual name of common controllers (1 Mod wheel, 7 Volume, 74 Cutoff and so on). |
| **MUTE** | on / off | Silences the output and keeps its settings. A note it is playing ends. |
| **RANGE** | 0-127 each end | Shown for **CC**, **Pitch bend** and **Aftertouch**: the values the output sweeps between. Default 0 to 127, the full range. Drag either end (hold **Shift** for fine moves); double-click to go back to the full range. For pitch bend the ends are shown as bend values, −8192 to +8191. |
| **NOTE** | C-2 · 0 to G8 · 127 | Shown for **Note**: the note it plays while the output is high. Default **C1 · 36**. Drag up or down to step through notes (through the scale when **IN SCALE** is on; hold **Shift** for slower), or click for the note pad. |
| **VEL** | 1-127 | Shown for **Note**: the note's velocity. Default 100. Drag, or click for a number pad. |
| **IN SCALE** | on / off | Shown for **Note**. On (default): the note snaps to the **SCALE**, and LFOs aimed at this note step through the scale. Off: the note as you picked it, and LFOs move it in semitones. Next to it, the scale's name, or "as picked". |

How each kind of output follows the slope:

- **CC**, **Aftertouch** and **Pitch bend** follow the slope across their **RANGE**. They send a new value only when
  it changes, at most every 4 ms.
- **Note** plays its note while the output is in the top half of its range and ends it when the output falls below
  the middle (with a little margin, so it doesn't flutter). In **LOOP** that is one note per cycle; on the gate
  outputs in **GATES** mode, one note per gate. If an LFO moves the note while it is playing, the old note ends and
  the new one starts.

In **LOOP** the outputs swing around the middle of their range. In **AD** and **AR** they rise from the bottom of
the range, except out 1 in **GATES** mode and all outputs in **AMPLITUDE** mode, which sit in the middle and can swing
either way (because **SHIFT** can turn them upside down).

### Number pad and note pad

Clicking a number box (CC number, velocity) opens a number pad; clicking a note box opens a note pad. Click the
buttons with the mouse: some hosts (Logic Pro, for example) keep the computer keyboard for themselves while a MIDI
effect is open. Where the host passes keys on, you can type too.

- **Number pad**: type the number, then **OK** (or **Return**). **DEL** deletes a digit. Click outside the pad (or
  press **Esc**) to cancel.
- **Note pad**: type a letter, an optional sharp (**#**) or flat (**b**) and an octave, such as **C#3** or **A-1**,
  or a MIDI note number such as **61**. A letter without an octave keeps the current octave. Ebb names notes as Logic
  and Live do: **60 = C3**. The pad tells you if the note is outside the scale and which note it will play instead.

## The LFOs

Click **LFOs** at the bottom left to open or close the LFO drawer. Whether it is open is saved with your project.

### The drawer bar

- **LFOs** button: opens and closes the drawer.
- The bar shows one name per destination that has LFOs aimed at it, with the numbers of those LFOs, and how many of
  the eight are in use. **Click a name** to switch all the LFOs aimed at that destination off, and click again to
  switch them back on. Their settings are kept; switched off, the name and numbers turn grey (also under the knob).
- **Randomize LFOs**: new random settings for all eight LFOs. Most go to **SHAPE**, **SLOPE**, **SMOOTHNESS** and
  **SHIFT**, fewer to **FREQUENCY**, at moderate amounts. If any outputs are playing notes (and not muted), one or
  more LFOs are also aimed at their notes, each on a different output, by a few steps.

### Each LFO

| Control | Range | What it does |
|---|---|---|
| Dice button (top right) | | New random settings for this LFO alone (never aimed at a note). |
| Destination | **None** (default), **Frequency**, **Shape**, **Slope**, **Smoothness**, **Shift**, **Out 1 note** to **Out 4 note** | What the LFO moves. |
| Shape buttons | **Sine** (default), **Triangle**, **Square**, **Saw**, **S&H** | The wave. **S&H** (sample and hold) jumps to a new random value each cycle. A dot rides the chosen shape to show where the LFO is now. |
| **FREE** / **SYNC** | | **FREE** (default): the speed in Hz. **SYNC**: the speed as a note length, locked to the song while it plays. |
| **SPEED** (FREE) | 0.02-30 Hz | How fast it cycles. Default 0.77 Hz. |
| **DIVISION** (SYNC) | 8 bars to 1/32 | One cycle per 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T or 1/32. Default 1/4. |
| **AMOUNT** | 0-100 % | How far it moves its destination. Default 50 %. |

How the LFOs work:

- **On a knob**, an LFO adds to the knob's position, up and down. At 100 % it can sweep the whole knob each way. Ebb's
  knobs have no separate depth control: the LFO's **AMOUNT** is the depth.
- **On an output's note**, 100 % moves the note an octave each way: in steps of the scale when that output's
  **IN SCALE** is on, in semitones when it is off. The LFO card says which. The note only matters while the output
  sends notes.
- **Several LFOs** can be aimed at the same destination: their movements add up.
- The LFOs move the panel's knobs and notes, not each other, and they run at control speed (there is no audio-rate
  mode: MIDI couldn't follow it).
- **SYNC** LFOs lock to the song position while the DAW plays. While it is stopped (with the **NOTES** or **FREE**
  clock) they keep running at the song's tempo.

## Using Ebb in your DAW

Ebb sends its MIDI to the instrument after it. Whatever you play on the track (notes, controllers and everything
else) passes through Ebb to the instrument as well, and notes can also feed Ebb's **CLOCK** and **TRIG** inputs.

The instrument has to listen to what Ebb sends: pick a CC number that your instrument responds to (or MIDI-learn the
instrument's control to it), and make sure it listens on MIDI channel 1.

### Logic Pro

1. On a software instrument track, click the **MIDI FX** slot above the instrument and choose
    **Audio Units > alittlesound > Ebb**.
2. Press play.

What Ebb sends goes only to that track's instrument (and to any MIDI FX below it). Notes in the track's regions, or
played on your keyboard with the track selected, reach Ebb's **CLOCK** and **TRIG** inputs.

To fire Ebb from another alittlesound MIDI effect (Terrain or Orbs), put that effect in the MIDI FX slot **above**
Ebb, and set Ebb's **TRIG** (or **CLOCK**) to **NOTES**. The other effect's notes then fire Ebb, and they still reach
the instrument.

### Ableton Live

Use the VST3 version: Live doesn't load Audio Unit MIDI effects, so the AU version doesn't appear there.

1. Load Ebb (VST3) on a MIDI track of its own.
2. On the track with your instrument, set **MIDI From** to Ebb's track, and in the second menu choose **Ebb**.
3. Set the instrument track's **Monitor** to **In** (or arm it), and press play.

Notes in clips on Ebb's track reach Ebb's **CLOCK** and **TRIG** inputs and pass through to the instrument.

To fire Ebb from another track (for example a track with Terrain or Orbs, or a track of MIDI clips), set that track's
**MIDI To** to Ebb's track.

### Bitwig Studio, Reaper and others

In DAWs that host MIDI effects on an instrument track, put Ebb (VST3 or CLAP) **before** the instrument on the same
track.

To fire Ebb from another MIDI effect (Terrain or Orbs), put that effect before Ebb on the same track.

### Chaining with other alittlesound MIDI effects

Ebb works well after Terrain or Orbs: they make the notes, Ebb turns each note into an envelope (**TRIG** on
**NOTES**) or uses them as a clock (**CLOCK** on **NOTES**), and their notes still reach the instrument. In Logic and
Bitwig or Reaper, put the other effect before Ebb on the same track; in Ableton Live, route the other track's
**MIDI To** to Ebb's track, as above.

## MIDI

### What goes in

- **Notes** feed **CLOCK** (with **CLOCK** on **NOTES**) and **TRIG** (with **TRIG** on **NOTES**), on the channel
  you choose for each (**Any** or 1-16).
- **Everything** that comes in passes through to the instrument unchanged: notes, controllers, pitch bend and so on.
- Ebb doesn't react to incoming controllers, and it has no MIDI learn of its own.

### What comes out

- Four outputs, each sending one of: a controller (CC 0-119), pitch bend, aftertouch (channel pressure), or a note.
- Everything goes out on **MIDI channel 1**.
- Controllers, pitch bend and aftertouch are sent only when their value changes, at most every 4 ms.
- If two outputs play the same note, Ebb ends the first before starting the second, so the instrument never gets a
  stuck note.
- When the DAW stops (with the **DAW** clock), Ebb ends any notes it is playing and stops.

### Automation

Every knob and switch on the panel is a plug-in parameter, so you can automate it in your DAW.

## Tips

- **Filter envelope per note**: **RAMP** on **AD**, **TRIG** on **NOTES**, **OUTPUTS** on **GATES**, and send out 2
  (the raw slope) to your synth's cutoff CC. Every note you play opens the filter, and **SLOPE** sets how snappy it
  is.
- **Held swells**: **RAMP** on **AR** and **TRIG** on **NOTES**: the slope rises while you hold a note and falls
  when you let go.
- **Four related modulations**: **OUTPUTS** on **PHASE** and **RAMP** on **LOOP** gives four copies of one wave, and
  **SHIFT** spreads them apart. Send them to four different controls for movement that hangs together.
- **Polyrhythms**: **OUTPUTS** on **FREQUENCY** gives four waves at different speed ratios; turn **SHIFT** to pick
  the ratios. Set **ALL NOTE** for a four-note pattern that drifts in and out of phase.
- **Slow drifts**: **CLOCK** on **FREE**, **RANGE** on **SLOW**, **FREQUENCY** low: changes over minutes.
- **Pitch bend wobble**: set an output to **Pitch bend** and narrow its **RANGE** around the middle for a gentle
  vibrato.
- **Melodies from slopes**: **ALL NOTE**, a scale, the dice, then aim an LFO at an output's note for a melody that
  moves through the scale.

## Troubleshooting

**Ebb doesn't do anything.**
With **CLOCK** on **DAW**, Ebb only runs while the DAW is playing: press play. Check that the instrument is after Ebb
(Logic: Ebb in the instrument track's MIDI FX slot; Live: the instrument track's **MIDI From** set to Ebb, and
**Monitor** on **In**). Look at **OUTPUTS NOW**: if the lanes move, Ebb is working, and the instrument isn't listening.

**The lanes move but my synth doesn't change.**
Your instrument has to respond to the CC Ebb sends (CC 16-19 at first). Change the CC number to one your instrument
uses, or MIDI-learn the instrument's control. Make sure it listens on MIDI channel 1, and that the output isn't
muted.

**AD or AR does nothing.**
With **CLOCK** on **FREE** and **TRIG** on **OFF**, nothing fires the slopes. Set **TRIG** to **NOTES** and play
notes, or use a clock, or switch to **LOOP**.

**Notes as the clock don't keep time.**
Notes that overlap count as one long pulse. Leave a gap between them. After the first note, Ebb needs a few pulses to
lock to the new clock.

**A note output plays the wrong note.**
With **IN SCALE** on, the note snaps to the **SCALE**. The note pad tells you which note it will play. Switch
**IN SCALE** off to play the note exactly as picked.

**Ebb doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects. Install the VST3 version and rescan.

**I can't type into the number boxes in Logic.**
Logic keeps the keyboard for its key commands while a MIDI effect is open. Click the pad's buttons with the mouse.

**Notes stop for a moment every 30 seconds.**
That's the demo. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/ebb/manual/>, with a PDF to
download.

For help with Ebb, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Ebb is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means you
accept the end user licence agreement that comes with it (`LICENSE` in the download).

Ebb uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Ebb is an independent project, based on the open-source code of a Eurorack tidal
modulator module: it is not made, approved or supported by the module's maker, and its panel is its own design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
