# Terrain 1.1.1

*User manual · alittlesound studios*

![The Terrain editor](images/Terrain.png)

Terrain is a drum pattern generator. It plays kick, snare and hi-hat notes in time with your song, and you steer
the groove by moving across a map of drum patterns rather than programming steps. Its pattern engine is the
open-source code of a Eurorack topographic drum sequencer module, carried over with as few changes as possible.
Turn three knobs and the beat changes smoothly from one style to another, or switch to three Euclidean loops for
evenly spread polyrhythms.

## At a glance

- **MIDI effect**: it makes MIDI notes for a drum instrument. It doesn't make sound itself.
- **Formats**: VST3, Audio Unit (MIDI FX) and CLAP on macOS; VST3 and CLAP on Windows.
- **Map of drum patterns**: **MAP X** and **MAP Y** move across a 5 × 5 map of patterns and blend between them.
  **CHAOS** adds random variation, new each bar.
- **Three fills**: one per drum, from silent to busy.
- **Euclidean mode**: three loops of 1 to 32 sixteenths, each with its hits spread evenly.
- **Swing**, **short or gated notes**, accents with their own velocity.
- **Clock**: follows your DAW, at ½×, 1× or 2× speed, or runs on its own tempo.
- **Reset**: a button, MIDI notes on a channel you choose, or an LFO.
- **Eight LFOs** that move the map, chaos, fills or reset, free-running or synced to the song.
- **Randomize all** and **Randomize LFOs** for instant new grooves.
- Notes you play into Terrain pass through to the instrument.

## Installing

Terrain runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Terrain-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Terrain.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Terrain.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Terrain.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Terrain doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Terrain-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Terrain.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Terrain.clap` | `C:\Program Files\Common Files\CLAP` |

    `Terrain.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Terrain is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Terrain in your DAW](#using-terrain-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Terrain is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows under **TOPOGRAPHIC DRUMS** in the name plate at the bottom left of the editor, and for 2 seconds every
30 seconds no new notes start, and the notes that are playing end. (Only Terrain's own notes pause: notes you play
into it still pass through.)

### Entering your key

1. Buy Terrain on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the big **TERRAIN** name in the name plate at the bottom left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Terrain checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Terrain in your projects.

After that, Terrain works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Terrain to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Terrain key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load a drum instrument on a track: Drum Machine Designer or Drum Kit Designer in Logic, a Drum Rack in Ableton
    Live, or any sampler or drum plug-in.
2. Add Terrain so its notes reach that instrument (see [Using Terrain in your DAW](#using-terrain-in-your-daw)). In
    Logic, that's the track's **MIDI FX** slot.
3. Press play in your DAW. Terrain plays kick on C1 (36), snare on D1 (38) and closed hat on F#1 (42), the usual
    General MIDI drum notes, so most kits play the right sounds straight away. If not, change the notes under
    **MIDI OUT**.
4. Turn **MAP X** and **MAP Y**, or drag the dot on the little map at the bottom left of the pattern view. The
    groove changes from one style to another as you move.
5. Turn **FILL BD**, **FILL SD** and **FILL HH** to make each drum sparser or busier.
6. Bring up **CHAOS** a little for variations that change every bar.
7. Open the **LFOs** drawer at the bottom, or just click **Randomize all**, and let the groove wander on its own.

## The panel

The panel reads from top left to bottom right. Each knob turns by dragging up or down (hold **Shift** for finer
steps, or use the mouse wheel); double-click a knob to put it back to its default. Hold the mouse over most controls for a short tip.

### Top bar

| Control | What it does |
|---|---|
| **WINDOW** 75% / 100% / 150% / 200% | The size of the editor. 100% is 1200 × 612 pixels (1200 × 840 with the LFO drawer open). The size is saved with your project. |
| **Randomize all** (dice) | A new groove: a new place on the map, a little chaos, new fills, sometimes swing, sometimes Euclidean mode (about one time in six), and new settings for all eight LFOs. See [Randomizers](#randomizers). |

### RESET and the clock

The card at the top left. Its caption says what a reset does: **back to step 1, no notes**.

| Control | Range | What it does |
|---|---|---|
| **RESET** (the big round button) | – | Sends the pattern back to its first step. It doesn't play a note itself: the next step to play is step 1. With the FREE clock it also restarts the clock, so the beat lands where you let go. |
| **CLOCK** | DAW / FREE | **DAW** (default): Terrain plays while your DAW's transport runs, in time with the song. **FREE**: Terrain runs on its own tempo, even when the DAW is stopped. See [Clock and transport](#clock-and-transport). |
| **TEMPO** | 40–240 BPM, default 120 | The tempo of the FREE clock. With the DAW clock the knob is faded and the text beside it shows the song's tempo (for example **DAW · 120 BPM**). |
| **SPEED** | ½× / 1× / 2×, default 1× | How fast the pattern goes. At 1× one pattern is one bar (the panel reminds you: **one pattern = one bar at 1×**). ½× stretches it over two bars; 2× fits it in half a bar. It works with both clocks. |

If any LFOs are aimed at Reset, numbered squares appear under the button (see [LFOs](#lfos)).

### MAP X, MAP Y and CHAOS

The top row of three knobs. In Drums mode they choose and vary the pattern. In Euclidean mode they become the
three loop lengths (see [Euclidean mode](#euclidean-mode)).

| Control | Range | What it does (Drums mode) |
|---|---|---|
| **MAP X** | 0–100 %, default 50 % | Moves across the map of drum patterns, left to right. |
| **MAP Y** | 0–100 %, default 50 % | Moves across the map, top to bottom. |
| **CHAOS** | 0–100 %, default 0 % | Random variation, new each bar. At the start of each bar every drum gets a random push, so weaker hits from the map come in and some hits turn into accents. 0 % plays the map exactly. |

When **SWING** is on, this knob's heading changes to **SWING** and its caption to **swing amount (no chaos while
Swing is on)**: it sets how late the swung notes come, and adds no random variation.

### MODE

The card at the top right.

| Control | Options | What it does |
|---|---|---|
| **MODE** | DRUMS / EUCLIDEAN, default DRUMS | **DRUMS**: patterns from the map. **EUCLIDEAN**: three independent loops, each with its own length and evenly spread hits. |
| **SWING** | OFF / ON, default OFF | The second sixteenth of each eighth note comes late. **CHAOS** sets how late. Swing works in Drums mode only (the caption under the buttons says so). |
| **NOTES** | SHORT / GATE, default SHORT | **SHORT**: each hit is a short note (10 ms), ideal for one-shot drum samples. **GATE**: each note lasts a step, for instruments that need a held note (such as samples set to play only while the key is down). |

### FILL BD, FILL SD and FILL HH

The second row of knobs, one per drum, in that drum's colour.

| Control | Range | What it does |
|---|---|---|
| **FILL BD** | 0–100 %, default 50 % | How many kick hits. |
| **FILL SD** | 0–100 %, default 50 % | How many snare hits. |
| **FILL HH** | 0–100 %, default 50 % | How many hat hits. |

In Drums mode each step of the map has a strength. A fill lets through the strongest steps first: low settings
give the bare backbone of the pattern, higher settings bring in the ghost notes and fills, and 0 % silences the
drum. The strongest steps are accents.

In Euclidean mode the fills set how many hits each loop has, spread as evenly as possible over its length. The
value under the knob shows it, for example **5 of 16**.

Under any knob that LFOs are aimed at, the word **LFO** and numbered squares show which LFOs move it.

### MIDI OUT

The tall card on the right.

| Control | Range | Default | What it does |
|---|---|---|---|
| **BD** **NOTE** / **CHANNEL** | any MIDI note 0–127 / channels 1–16 | C1 · 36, channel 10 | The note and channel the kick plays. |
| **SD** **NOTE** / **CHANNEL** | 0–127 / 1–16 | D1 · 38, channel 10 | The note and channel the snare plays. |
| **HH** **NOTE** / **CHANNEL** | 0–127 / 1–16 | F#1 · 42, channel 10 | The note and channel the hat plays. |
| **VELOCITY** **NORMAL** | 1–127 | 96 | The velocity of ordinary hits. |
| **VELOCITY** **ACCENT** | 1–127 | 127 | The velocity of accented hits (the dark steps in the pattern view). |
| **RESET FROM** | Off / Any / Channel 1–16 | Off | MIDI notes on this channel reset the pattern to step 1 and aren't passed on. **Any** uses notes on every channel. See [Reset from MIDI notes](#reset-from-midi-notes). |

Click a note or channel box to open its list. Notes are named as Logic and Ableton Live name them, with the number
after the dot: middle C is C3 · 60, so C1 · 36 is the usual kick note.

### The name plate

**TERRAIN · TOPOGRAPHIC DRUMS** at the bottom left. Click the **TERRAIN** name to open the licence panel. In demo
mode a **DEMO** badge sits under it.

### The pattern view

The wide card at the bottom shows what Terrain is playing. You can't edit steps here: it follows the knobs.

**In Drums mode** it shows the map on the left: a 5 × 5 grid of dots, one for each of the map's drum patterns,
with a larger dot where **MAP X** and **MAP Y** are now. Between the grid points Terrain blends the neighbouring
patterns. You can click or drag the dot to set **MAP X** and **MAP Y** together (the knobs follow, and your DAW
records the move as automation if you're writing it). Double-click the map to go back to the middle.

To the right are three rows of 32 steps, one row per drum: one bar at 1×, so each step is a 32nd note.

- **Dark** steps are accents, **light** steps are ordinary hits (the legend says **dark: accent · light: hit**).
- **Shaded** empty steps fall on the beat, every eighth step.
- While the pattern runs, an outline shows the step playing now.
- The rows show the map and fills as they are now, LFOs included. Chaos isn't shown: its variations change every
  bar.

**In Euclidean mode** the map is replaced by **LOOPS**, which lists each loop as hits in length, for example
**BD 5 in 16**, counted in sixteenths. Each row shows one loop from its start, one sixteenth per box, with shaded
boxes on the beat (every fourth). Boxes past the loop's length are dimmed. A hit on a loop's first step is an accent
(**accent = first step of each loop**).

### The LFO bar

The bar along the bottom of the editor is always there.

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the drawer with the eight LFOs. The editor grows taller while it's open. Whether it's open is saved with your project. |
| The names beside it | One name for each control that LFOs are aimed at, with the LFOs' numbers. Click a name to switch all the LFOs aimed at that control off (the name turns grey and is struck through) or back on. Their settings stay. With nothing aimed anywhere, it says **0 of 8 LFOs in use**. |
| **Randomize LFOs** (dice) | New random settings for all eight LFOs. |

## Drums mode: the map

The map holds 25 drum patterns, arranged so that neighbouring patterns are related. **MAP X** and **MAP Y** pick a
place on it, and Terrain blends the patterns around that place, so moving a knob changes the groove smoothly
rather than jumping. Each pattern gives every step a strength for each drum. The **FILL** knobs set how strong a
step must be to play, and the very strongest steps play as accents.

Ways to use it:

- **Find a groove, then thin it out.** Move around the map with the fills fairly high to hear the shape, then bring
  each fill down until only the hits you want are left.
- **Perform with the map.** Small moves of **MAP X** and **MAP Y** give related variations; big moves change the
  style.
- **Add life with CHAOS.** Low settings (10–30 %) add occasional extra hits and accents, different every bar. High
  settings get busy and unpredictable.
- **Swing it.** Turn **SWING** on and use **CHAOS** (now labelled **SWING**) as the amount: from straight at 0 % to a
  strong shuffle at 100 % (the late sixteenth then lands about two-thirds of the way through each eighth note).

## Euclidean mode

Click **EUCLIDEAN** and Terrain plays three independent loops instead of the map: one for kick, one for snare, one
for hat. The six knobs change job, and their headings follow:

| Knob | Becomes | Range |
|---|---|---|
| **MAP X** | **LENGTH BD**: steps in the kick loop | 1–32 sixteenths |
| **MAP Y** | **LENGTH SD**: steps in the snare loop | 1–32 sixteenths |
| **CHAOS** | **LENGTH HH**: steps in the hat loop | 1–32 sixteenths |
| **FILL BD / SD / HH** | hits in each loop, spread evenly | 0 up to the loop's length |

The value under each knob shows the result: **16 steps** under a length, **5 of 16** under a fill. Each loop
repeats on its own, so loops of different lengths drift against each other and make polyrhythms: try 16, 12 and 7.
A hit on the first step of a loop plays as an accent.

There is no separate rotation control. To shift where the loops start against the bar, reset them at the moment you
want (the **RESET** button, a reset note or an LFO aimed at Reset). Swing and Chaos don't apply in Euclidean mode.

At ½× and 2× speed the loops' steps become eighths or 32nds.

## Clock and transport

### DAW clock

With **CLOCK** on **DAW**, Terrain plays only while your DAW's transport runs, at the song's tempo.

- The pattern is locked to the song position: at 1×, step 1 falls on every bar line. Start from any bar, loop a
  section or click somewhere on the ruler, and Terrain picks up exactly where it would be had it played from the
  start of the song.
- At ½× the pattern starts on every other bar; at 2× on every half bar.
- Stopping the transport ends any notes still playing.
- A reset (button, note or LFO) moves the pattern's start to that moment. It stays shifted until the song position
  jumps or you stop and start again, when it lines up with the bars once more.

### FREE clock

With **CLOCK** on **FREE**, Terrain runs on its own at the **TEMPO** knob's speed (times **SPEED**), whether the
DAW plays or not. It doesn't line up with the song's bars: use **RESET** or a reset note to start the pattern
where you want it. If your DAW pauses MIDI effects while it's stopped, Terrain pauses with it.

Switching between the clocks ends any notes playing and picks up the pattern again.

### Reset from MIDI notes

Set **RESET FROM** to a channel (or **Any**) and every note-on on that channel sends the pattern back to step 1, at
the exact moment the note plays. The note number and velocity don't matter. These notes (and their note-offs)
stop at Terrain; they don't reach the instrument. Everything else you play or send into Terrain (other channels,
controllers, pitch bend) passes through to the instrument.

Uses: restart the pattern at the start of each section from a MIDI clip, play resets live from a keyboard, or
reset Euclidean loops on an off-beat to shift them.

With the FREE clock a reset note also plays step 1 straight away, on the note.

## LFOs

Terrain has eight LFOs. Click **LFOs** at the bottom of the editor to open the drawer: one card per LFO, side by
side.

The LFOs work like control voltages patched into the module's inputs: each one adds to the knob it's aimed at,
moving it up and down around where you set it. They move the knobs' effect, not the knobs themselves.

### An LFO card

| Control | Range | Default | What it does |
|---|---|---|---|
| Dice (top right of the card) | – | – | New random settings for this LFO only. |
| Destination list | None, Map X, Map Y, Chaos, Fill BD, Fill SD, Fill HH, Reset | None | What the LFO moves. In Euclidean mode the first three are named **Length BD**, **Length SD** and **Length HH**. |
| Shape buttons | Sine, Triangle, Square, Saw, S&H | Sine | The wave. S&H (sample and hold) jumps to a new random level each cycle. Hold the mouse over a button to see its name. |
| **FREE** / **SYNC** | – | FREE | **FREE**: the speed is in Hz. **SYNC**: the speed is a note length, in time with the song. |
| **SPEED** (FREE) | 0.02–30 Hz | 0.77 Hz | How fast the LFO cycles. The caption reads **SPEED** in FREE mode. |
| **DIVISION** (SYNC) | 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T, 1/32 | 1/4 | One cycle's length. The same knob as SPEED; its caption reads **DIVISION** in SYNC mode. |
| **AMOUNT** | 0–100 % | 50 % | How far the LFO moves its destination, up and down. At 50 % it swings a knob up to 50 points either side of where you set it. |

Synced LFOs follow the song position while the transport runs, so they line up with the bars every time you play.
While the transport is stopped they keep running at the song's tempo.

### How LFOs combine

- Several LFOs can aim at the same destination: their movements add up.
- The result stays within the knob's range (0–100 %). An LFO on a knob at 0 % only pushes it upwards.
- **Reset** works differently: an LFO aimed at Reset resets the pattern each time its wave rises above the middle
  (the card says **resets each time it rises**). A synced LFO shorter than the pattern cuts it short and restarts
  it, once per cycle. AMOUNT only needs to be above 0 %.

### Seeing the LFOs at work

- Numbered squares under each knob (and under the RESET button) show which LFOs are aimed there. Grey squares mean
  they're switched off in the LFO bar.
- While your DAW is running Terrain, a light dot rides each modulated knob's ring where the LFOs push it right now,
  over a faint band that shows how far they can reach.
- A small dot rides each LFO's chosen shape button, showing where it is in its cycle.
- The pattern view follows the LFOs too, so you can watch the pattern change.

### Switching LFOs off and on

Click a name in the LFO bar (for example **Map X 1 3**) to switch all the LFOs aimed at that control off at once,
for a straight section, and click again to bring them back. Their settings stay as they were. These switches can
be automated in your DAW, so a chorus can wander while a verse stays put.

## Randomizers

All three randomizers aim for something playable rather than chaos.

| Button | What it changes |
|---|---|
| **Randomize all** (top right) | Mode (Euclidean about one time in six). In Drums mode: anywhere on the map, and **CHAOS** between 0 and 35 %. In Euclidean mode: three loop lengths from about 5 to 32 steps. In both: **FILL BD** 30–80 %, **FILL SD** 20–70 %, **FILL HH** 30–90 %, **SWING** on about one time in four, and all eight LFOs. Clock, notes, channels and velocities stay as they are. |
| **Randomize LFOs** (LFO bar) | All eight LFOs. |
| Dice on an LFO card | That LFO only. |

A randomized LFO is aimed mostly at the map, chaos or fills, and only now and then at Reset. It moves slowly
(from 8 bars down to a dotted eighth when synced; 0.02 Hz to about 2.3 Hz when free), with an amount between 10 and
45 % (100 % when it's aimed at Reset). It's synced about two times in three.

## Using Terrain in your DAW

Terrain makes MIDI notes. They have to reach a drum instrument, and how you route them depends on your DAW. Its
audio output is silent.

### Logic Pro

1. Create a **Software Instrument** track and load a drum instrument in its **Instrument** slot: Drum Machine
    Designer, Drum Kit Designer, Quick Sampler, Sampler or any drum plug-in.
2. Click the track's **MIDI FX** slot (above the Instrument slot) and choose **Audio Units > alittlesound >
    Terrain**.
3. Press play.

Terrain's notes go only to that track's instrument (and to any MIDI FX in the slots below it). Notes you play on
that track pass through, except on the **RESET FROM** channel, if you've set one.

To trigger Ebb from Terrain's drum hits, put Terrain in the MIDI FX slot above Ebb on the same track.

### Ableton Live

Live doesn't load Audio Unit MIDI effects, so use the **VST3** (the AU won't appear in Live).

1. Load **Terrain (VST3)** on its own MIDI track.
2. On your drum track (a Drum Rack or any drum instrument), set **MIDI From** to Terrain's track, and in the menu
    below it choose **Terrain**.
3. Press play.

Only the tracks you route this way receive Terrain's notes; you can route several drum tracks from the same Terrain.
If you don't hear anything, set the drum track's **Monitor** to **In**.

Clips on Terrain's own track play into Terrain: use them for reset notes on the **RESET FROM** channel. Other notes
in them pass through to the drum track.

To trigger Ebb from Terrain, set Ebb's track's **MIDI From** to Terrain's track in the same way.

### Bitwig Studio, Reaper and others

In DAWs that host MIDI effects on an instrument track (Bitwig Studio, Reaper, Cubase, FL Studio and others), put
Terrain (VST3 or CLAP) **before** the drum instrument on the same track, and press play. To trigger Ebb (or another
MIDI effect) from Terrain's notes, put Terrain before it in the chain.

### Matching your drum kit

Terrain starts on the General MIDI drum notes: kick **C1 · 36**, snare **D1 · 38**, closed hat **F#1 · 42**, all on
channel 10.

- **Ableton Drum Rack**: the first pads are C1 (36) upwards, so the kick plays the bottom-left pad. Check which pads
  hold your snare and hat and pick those notes under **MIDI OUT**.
- **Logic Drum Kit Designer and Drum Machine Designer**: their kits usually follow the General MIDI layout, so the
  defaults play kick, snare and closed hat. If a kit is laid out differently, pick the notes under **MIDI OUT**.
- **Samplers and other drum plug-ins**: look up which note each sound is on and set it under **MIDI OUT**. Some
  instruments name notes an octave differently (calling 36 C2): go by the number after the dot.
- **Open hats**: set **HH** to **A#1 · 46** for a general MIDI open hat, or to any other sound you like: the three
  "drums" are just three voices of rhythm. Try a rimshot, a clap or a percussion sound.
- **Channels**: most drum instruments listen on all channels, so the channel rarely matters. Use different channels
  to send each drum to a different part of a multi-timbral instrument, or to a different track in DAWs that can
  split MIDI by channel.

## MIDI

- **Out**: a note-on and note-off for each hit, on each drum's note and channel, at the **NORMAL** or **ACCENT**
  velocity. A note never overlaps itself: if a drum plays the same note again (or two drums share a note), the
  earlier note ends first.
- **In**: notes on the **RESET FROM** channel reset the pattern and stop there. Everything else passes through to
  the instrument unchanged.
- **No MIDI learn or CC map**: Terrain doesn't respond to controllers itself. Every knob, button and LFO setting is a
  plug-in parameter, so you can automate it, or map a hardware controller to it with your DAW's own controller
  assignment (Logic's Controller Assignments, Live's MIDI Map, and so on).

## Tips

- **Automate the map, not the steps.** Write slow automation for **MAP X** and **MAP Y** across a song: the beat
  evolves without ever being copy-pasted.
- **Fills as arrangement.** Pull **FILL HH** down for a verse and up for a chorus; drop **FILL BD** to zero for a
  breakdown.
- **A slow S&H on CHAOS** (synced to 4 bars, small amount) gives a groove that's sometimes plain and sometimes busy.
- **A triangle on FILL HH** at 2 or 4 bars makes the hats build and fall away.
- **A square LFO on Reset**, synced to **1/2.** (three beats), restarts a one-bar pattern every three beats: an odd
  loop that drifts against the 4/4 bar.
- **Euclidean cross-rhythms**: kick 16 steps with 4 hits, snare 12 steps with 3 hits, hat 7 steps with 5 hits.
- **Two Terrains**: one in Drums mode for kick and snare (set its hat fill to zero) and one in Euclidean mode for
  percussion, both playing the same kit.
- **GATE for samplers**: if your sampler plays only while a key is held, switch **NOTES** to **GATE** so short hits
  aren't cut off.

## Troubleshooting

**I press play but hear nothing.**
Check the routing (above): the notes must reach a drum instrument. In Ableton Live, set the drum track's
**Monitor** to **In**. Check the fills aren't at 0 %, that the notes under **MIDI OUT** match sounds in your kit,
and that the demo isn't in one of its 2-second pauses.

**It plays the wrong drums.**
Pick the right notes under **MIDI OUT** for your kit. Go by the note number: DAWs name octaves differently.

**The pattern doesn't line up with the bars.**
With the FREE clock it isn't meant to: press **RESET** on the beat, or switch to the DAW clock. With the DAW clock,
a reset shifts the pattern until you stop and start again.

**Swing does nothing.**
Swing works in Drums mode only, and **CHAOS** (labelled **SWING** while it's on) sets the amount: at 0 % the beat
is straight.

**Notes I play on the track don't reach the instrument.**
They're probably on the **RESET FROM** channel (or it's set to **Any**): those notes reset the pattern and stop at
Terrain. Set **RESET FROM** to another channel or **Off**.

**The pattern view stands still while the song plays.**
Some DAWs, Logic for one, don't run a MIDI effect when they don't need it, for example when the track isn't
playing anything. The panel then shows the knobs' own values. It comes back to life as soon as the DAW runs
Terrain again.

**Hits sound cut short, or don't sound at all, in my sampler.**
Switch **NOTES** to **GATE**.

## Copyright and licences

Terrain is **free software**, licensed under the **GNU General Public License, version 3 or later** (GPL-3.0). The
full licence text is in `LICENSE` in the download. You may copy, share and change Terrain under the terms of that
licence. Buying Terrain gets you a licence key that removes the demo limits; it doesn't take away any of the
freedoms the GPL gives you.

Who wrote which part:

- **The pattern engine**: Copyright 2011–2012 Emilie Gillet, under the GPL, version 3 or later. Terrain uses it with
  small changes so that it runs inside a plug-in (one engine for each copy of Terrain, and settings taken from the
  plug-in).
- **The AVR library** the engine relies on: Copyright 2009 Emilie Gillet, under GPL-3.0.
- **Terrain itself** (the engine's main loop for the plug-in, the DAW clock, the LFOs, the MIDI notes, the plug-in
  and its user interface): Copyright 2026 alittlesound, under the GPL, version 3 or later.

**No warranty.** Terrain comes with no warranty, to the extent permitted by law, as the GPL sets out in sections 15
and 16 of `LICENSE`.

**Source code.** Terrain's source code is available at
<https://github.com/alittlesound/fmdrum81-terrain-source>.

Terrain is an independent project, based on the open-source code of a Eurorack drum sequencer module. It is not
made, approved or supported by the module's maker, and its panel is its own design.

Terrain also includes open-source components that keep their own licences: the iPlug2 framework (zlib-style
licence), the Steinberg VST 3 SDK (MIT), CLAP (MIT), the NanoVG drawing library (zlib) and the Titillium Web font
(SIL Open Font License 1.1). They are listed in `NOTICE.md` in the download, with their licence texts.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
