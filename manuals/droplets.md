# Droplets 1.1.1

*User manual · alittlesound studios*

![The Droplets editor](images/Droplets.png)

Droplets is a granular processor and multi-tap delay. It records what you play into it and scatters it back as
grains, forwards or reversed, pitched and shaped, or, with **SIZE** turned fully right, as a rhythmic delay with
taps you can lock to a tempo. Four recording qualities take it from clean digital to worn cassette. Droplets is an
independent project, inspired by an open-source Eurorack granular processor module, with twelve LFOs and MIDI added
for use in your DAW.

## At a glance

- **Audio effect**, stereo in and out (a mono input feeds both sides). VST3, Audio Unit and CLAP on the Mac; VST3
  and CLAP on Windows.
- **Grain mode** and, with SIZE fully right, **delay mode**. The labels on the panel change to match.
- **FREEZE** holds the buffer; **SEED** starts grains by hand, or taps a tempo in delay mode.
- **Four qualities:** Hi-Fi, Cool Digital, Warm Tape and Worn Cassette, with buffers from 4 to 16 seconds (twice
  that in mono).
- Eight sound knobs, each with a second knob that adds randomness, drift or LFO depth.
- **Twelve LFOs** with five shapes, free, tempo-synced and audio-rate modes, and Pitch Follow.
- **MIDI:** notes can set the note Pitch Follow follows, and can play the SEED input.
- Randomize buttons for everything or just the LFOs.

## Installing

Droplets runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Droplets-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Droplets.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Droplets.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Droplets.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Droplets doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Droplets-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Droplets.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Droplets.clap` | `C:\Program Files\Common Files\CLAP` |

    `Droplets.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Droplets is an audio effect: load it on an audio track, a bus or a return/send.

## Licence key and demo mode

Droplets is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **ALITTLESOUND** name at the top left of the editor, and the sound goes quiet for 2 seconds
every 30 seconds, with short fades so it doesn't click.

### Entering your key

1. Buy Droplets on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **ALITTLESOUND** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Droplets checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Droplets in your projects.

After that, Droplets works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Droplets to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Droplets key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Droplets on a track with something melodic or rhythmic on it, and press play. With the default settings you
    hear the dry sound with a steady stream of grains and a little reverb.
2. Turn **DENSITY** left of noon for more steady grains, or right of noon for grains at random moments.
3. Turn **TIME** up to take grains from further back in the buffer, and **SIZE** to make them longer. Turn SIZE left
    of about a third for reversed grains.
4. Turn the **RANDOM** knob next to **PITCH** a little to the right: each grain now gets its own pitch.
5. Click **FREEZE**. Droplets stops recording and keeps playing grains from what it holds.
6. Turn **SIZE** fully right. **DELAY MODE** lights up on the left: Droplets is now a delay. **DENSITY** sets the
    delay time and **TIME** picks which multiple of it you hear.
7. Try **Worn Cassette** in **QUALITY · BUFFER LENGTH** for a wobbly, lo-fi tape sound.

## The panel

### Top bar

| Control | What it does |
|---|---|
| **ALITTLESOUND** | Opens the licence panel. **DEMO** shows next to it until you enter a key. |
| **WINDOW** 75% / 100% / 150% / 200% | The size of the editor. 100% is 1200 points wide. Droplets remembers the size in your project. |
| **Randomize all** | New random settings for the eight sound knobs, their eight second knobs and all twelve LFOs (see [Randomizing](#randomizing)). |

### The left rail: FREEZE, SEED and SEED MODE

| Control | What it does |
|---|---|
| **FREEZE** | Click to hold the buffer; it fills in. Click again to let go. |
| **SEED** (tap) | Grain mode: starts a grain. Delay mode: taps the tempo. Each click holds SEED down for 150 ms. Pressed while **LATCHED**, it switches SEED MODE to **GATED**, as on the original module. |
| **SEED MODE**: **LATCHED** / **GATED** | **LATCHED** (default): grains keep coming at the DENSITY rate. **GATED**: grains only while SEED is held (or an LFO or MIDI note holds it). |
| **Size fully right: delay mode** | A reminder. In delay mode it changes to a red **DELAY MODE** sign. |

FREEZE and SEED show **LFO** tags when LFOs are aimed at them.

### The eight sound knobs

Each card has a big knob with its value underneath, a hint line under the name, and a second, smaller knob on the
right. In delay mode the hint lines, values and some of the second knobs change (see [Delay mode](#delay-mode)).
The ranges and defaults below are for grain mode.

| Control | Range | Default | What it does in grain mode |
|---|---|---|---|
| **TIME** | 0–100 % back | 12 % back | Where grains are taken from: "newest ‹ › oldest audio". 0 % is what you're playing now; 100 % the oldest audio in the buffer. |
| **DENSITY** | see below | steady 4.7/s | "grain rate · off at noon". Left of noon: steady grains, from under one a second near noon to about 130 a second fully left. Right of noon: grains at random moments, up to about 65 a second fully right. At noon: no grains in LATCHED, and only the grains you start with SEED in GATED ("taps"). The readout shows the rate, for example "steady 4.7/s" or "random 12/s". |
| **PITCH** | −24 to +24 st | 0 st | "± 2 octaves, notched". Transposes the grains. The knob has flat spots on 0, ±1, ±3, ±4, ±7, ±12 and ±24 semitones. |
| **SIZE** | rev 4 s … 8 ms … 4 s, then delay | 139 ms | "reverse ‹ › forward · ∞". Grain length and direction. The shortest grains are at about a third of the way round. Left of that the grains play backwards, getting longer towards fully left; right of it they play forwards, getting longer as you turn right. Fully right is delay mode. |
| **SHAPE** | 0–100 % | 70 % | "grain envelope". The volume shape of each grain, as drawn around the knob: a hard-edged box fully left, then a sharp attack that fades out, then a smooth bell, then a slow swell that stops sharply fully right. |
| **DRY / WET** | 0–100 % | 50 % | "input ‹ › effect". The mix of your dry signal and the grains. Fully dry is the same level as the input. |
| **FEEDBACK** | 0–100 % | 20 % | "output back into the buffer". Feeds Droplets' output back into its recording, for grains of grains and longer, building echoes. High settings can build up a lot: bring it down if the sound keeps growing. |
| **REVERB** | 0–100 % | 30 % | "amount and length". Adds reverb to the whole output, dry signal included. Turning it up makes it both louder and longer. |

### The second knobs: RANDOM, DRIFT, FILTER and LFO DEPTH

All second knobs go from −100 to +100 %, default 0 %. What they do, and the two lines printed under them, depend on
the knob, the mode, and whether an LFO is aimed at that knob.

**TIME, PITCH, SIZE and SHAPE** (as on the original module, these knobs change job):

| Situation | Label | What it does |
|---|---|---|
| Grain mode, no LFO | **RANDOM**, "− mostly subtle · even +" | Each grain gets a random change. Right of noon: every grain gets an even amount, more as you turn. Left of noon: the amount itself varies from grain to grain, so most grains stay close and some stray further. For PITCH, fully turned reaches two octaves. |
| Grain mode, LFO aimed here | **LFO**, "− random · depth +" | Right of noon: LFO depth. Left of noon: the LFO sets how much randomness each grain gets, instead of moving the knob directly. |
| Delay mode, no LFO (Time, Pitch, Shape) | **DRIFT**, "− slow · fast +" | A wandering, random drift, slow left of noon and fast right of noon; the further from noon, the wider it wanders. |
| Delay mode, LFO aimed here (Time, Pitch, Shape) | **LFO**, "− drift · depth +" | Right of noon: LFO depth. Left of noon: the LFO sets how much drift there is. |
| Delay mode (Size) | **FILTER**, "− low-pass · high-pass +" | A filter on the echoes: left of noon darker, right of noon thinner. |

**DENSITY, DRY / WET, FEEDBACK and REVERB:**

| Label | What it does |
|---|---|
| **LFO DEPTH**, "− inverted · normal +" | How far the LFOs aimed at that knob move it. Right of noon moves it the LFO's way, left of noon turns the LFO upside down. It does nothing until an LFO is aimed there. |

All second knobs have a small dead zone at noon and are gentle near the centre, so small amounts are easy to set.
At full depth a full-strength LFO can swing TIME, SIZE and SHAPE beyond their whole range, PITCH by up to 60
semitones either way, and DENSITY, DRY / WET, FEEDBACK and REVERB across their whole range.

Under a knob that LFOs are aimed at, a small **LFO** tag shows numbered squares, one per LFO:

- **Filled:** that LFO is reaching the knob.
- **Outlined:** the second knob is at 0, so the LFO has no effect yet.
- **Grey:** the LFOs for that knob are switched off in the LFO bar.

While audio runs, a light dot rides the ring of each modulated knob, showing where the LFOs push it right now, over
a faint band showing how far they can reach. (For TIME, PITCH, SIZE and SHAPE with the second knob left of noon,
the dot shows the LFO's share without the randomness.)

### QUALITY, BUFFER, levels and MIDI

| Control | Range | Default | What it does |
|---|---|---|---|
| **QUALITY · BUFFER LENGTH** | Hi-Fi, Cool Digital, Warm Tape, Worn Cassette | Hi-Fi | How the buffer is recorded, and how long it is (see [Recording quality](#recording-quality)). Each button shows its format and buffer length. |
| **BUFFER**: **Stereo** / **Mono** (2× time) | | Stereo | Mono records one channel for twice as long. |
| **INPUT** | Off, −59.9 to +18 dB | 0.0 dB | Level into Droplets. It sets the level of the recording and of the dry sound. Fully left is **Off**. |
| **OUTPUT** | Off, −59.9 to +12 dB | 0.0 dB | Level out of Droplets, after everything else. |
| **ROOT** | C0–C5 | C3 | The note that audio-rate LFOs with **PITCH FOLLOW** follow, until a MIDI note arrives. Then the readout shows that note with a green **MIDI** tag. (Droplets calls MIDI note 60 C3.) |
| **PITCH FROM** | Any channel, Channel 1–16 | Any channel | "notes set Root": MIDI notes on this channel set the note Pitch Follow follows. |
| **SEED FROM** | Off, Any channel, Channel 1–16 | Off | "notes play SEED": MIDI notes on this channel play the SEED input (see [MIDI](#midi)). |

ROOT and the PITCH FROM notes don't transpose the grains: use **PITCH** for that.

### The LFO bar

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the drawer with the twelve LFOs. The window grows to make room. Droplets remembers whether it's open. |
| The names in the bar | One for each control that LFOs are aimed at, with its LFO numbers. Click a name to switch all the LFOs aimed at that control off; their settings stay. Click again to switch them back on. A switched-off name is grey and crossed out. The bar also shows how many of the twelve LFOs are in use. |
| **Randomize LFOs** | New random settings for all twelve LFOs. |

### Using the controls

- **Knobs:** drag up or down. Hold **Shift** while dragging for finer steps. The mouse wheel works too.
- **Double-click** a knob to put it back to its default.
- Hold the mouse over a control for a short tooltip.
- Every control can be automated in your DAW. The second knobs show up as "Time Atten", "Density LFO Depth" and so
  on, the LFO settings as "LFO 1 Speed", "LFO 1 Amount" and so on, and the bar's switches as "LFOs to Time" and so
  on. Your DAW shows the grain-mode value texts; the panel shows the labels as they are.

## Grain mode

Droplets records its input all the time (except while frozen) and plays short pieces of that recording as grains.

- **DENSITY** sets how often grains start, **TIME** where in the buffer they come from, **SIZE** how long they are
  and which way they play, **PITCH** their pitch and **SHAPE** their volume shape.
- The second knobs on TIME, PITCH, SIZE and SHAPE give each grain its own random variation.
- **FEEDBACK** records the output back into the buffer, so grains are made from earlier grains.

### SEED and SEED MODE

| SEED MODE | What happens |
|---|---|
| **LATCHED** | Grains keep coming at the DENSITY rate. Pressing SEED switches to GATED. |
| **GATED** | Each press of SEED starts a grain, and more follow at the DENSITY rate while SEED is held: 150 ms for each tap, as long as a MIDI note is held, or while an LFO aimed at Seed is high. With DENSITY at noon ("taps"), each tap or note starts just one grain. |

### When something plays the SEED input

When an LFO is aimed at **Seed**, or **SEED FROM** is set to a channel, Droplets treats that as a signal in the
SEED input, and in **LATCHED** mode DENSITY changes job ("divider ‹ › chance"):

| DENSITY | What happens to each incoming pulse |
|---|---|
| Left of noon | A divider: one grain every 1, 2, 3, 4, 6, 8, 12 or 16 pulses ("div 4"), fewer the further left. |
| Noon | Off. |
| Right of noon | Chance: each pulse starts a grain with a probability that grows as you turn right ("chance 40 %"). |

In GATED mode, DENSITY keeps its normal job and the pulses hold the gate open.

### FREEZE in grain mode

FREEZE stops recording. The grains keep playing from what's in the buffer, so you can stop the music and keep
playing with the frozen sound, moving TIME to pick the part you want.

## Delay mode

Turn **SIZE** fully right and Droplets becomes a multi-tap delay; **DELAY MODE** lights up on the left rail. (It
switches in at the very end of the knob and back out just below it, with a short crossfade either way.) The
labels change to match:

| Control | In delay mode |
|---|---|
| **DENSITY** | "base delay time" (LATCHED, nothing on SEED): the delay time, shown in ms or s. It's longest (the whole buffer) at noon and gets shorter as you turn either way. Right of noon also blends in a second, wandering tap at about three-quarters of the time, for a less regular echo. Small knob movements are ignored, so the delay time doesn't jitter. |
| **DENSITY** | "clock ratio" (GATED, or something on SEED): the delay time as a ratio of the tapped or received tempo, shown as "clock × 1/4" and so on. Left of noon: ×1/16, 1/8, 1/4, 1/2 or 1. Right of noon: ×1, 1/2, 1/3, 1/4, 1/6, 1/8, 1/10, 1/12 or 1/16. |
| **TIME** | "multiple of the base time": which echo you hear, from ×1 to ×16 times the delay time. When frozen: which slice of the buffer loops ("slice 40 %"). |
| **PITCH** | "pitch shifter": shifts the pitch of the echoes. |
| **SIZE** | "fully right: delay mode". Turn it down to go back to grains. Its second knob becomes **FILTER**. |
| **SHAPE** | "echo volume shape": the volume shape of each echo, from hard-edged to swelling. |
| **SEED** | Taps the tempo: the time between taps becomes the clock that DENSITY divides. Pressing SEED switches to GATED, so DENSITY becomes a clock ratio. MIDI notes on **SEED FROM**, or an LFO aimed at Seed, set the clock too. |
| **FREEZE** | Stops recording and cuts the buffer into slices one delay time long; TIME picks the slice that loops. |

DRY / WET, FEEDBACK and REVERB work as in grain mode. With FEEDBACK up, the echoes repeat.

## Recording quality

| Quality | Format | Stereo | Mono | Sound |
|---|---|---|---|---|
| **Hi-Fi** | 48 kHz · 16 bit | 4 s | 8 s | Clean. The default. |
| **Cool Digital** | 32 kHz · 12 bit | 8 s | 16 s | Early digital: a little grain and grit. The dry signal is reduced to 12 bits too. |
| **Warm Tape** | 24 kHz · 12 bit | 11 s | 21 s | Softer and warmer, like tape. |
| **Worn Cassette** | 24 kHz · 8 bit · wobble | 16 s | 32 s | Grainy, with wow and flutter. The wobble moves the whole output, dry signal included, and the dry signal is reduced to 8 bits too. |

- The buffer length sets how far back **TIME** reaches and the longest delay.
- In Hi-Fi the reverb is brighter; in the other three it's darker.
- Changing the quality, or switching between **Stereo** and **Mono**, empties the buffer (the sound fades back in)
  and lets go of FREEZE.

## FREEZE, SEED and your project

FREEZE and SEED aren't saved with your project, and neither is the recording: when you open a project, Droplets
starts with an empty buffer and FREEZE off. Everything else, including the window size and whether the LFO drawer is
open, is saved.

## The LFOs

Click **LFOs** in the bar under the panel to open the drawer. There are twelve LFOs, each with the same controls.

| Control | Range | Default | What it does |
|---|---|---|---|
| Dice button | | | New random settings for this LFO. |
| Destination | None, Density, Time, Pitch, Size, Shape, Feedback, Dry / Wet, Reverb, Seed, Freeze | None | What the LFO moves. |
| Shape | Sine, Triangle, Square, Saw, S&H | Sine | The wave. S&H (sample and hold) jumps to a new random level once per cycle. |
| **FREE / SYNC / AUDIO** | | FREE | How the speed is set (below). |
| **PITCH FOLLOW** | Off / On | Off | Shown in AUDIO mode only: the LFO runs at a multiple of the followed note. |
| **SPEED / DIVISION / RATIO** | see below | 0.77 Hz | How fast. Its name changes with the mode. |
| **AMOUNT** | 0–100 % | 50 % | How strong the LFO is. |

| Mode | Knob name | Range |
|---|---|---|
| **FREE** | SPEED | 0.02–30 Hz |
| **SYNC** | DIVISION | 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T, 1/32 |
| **AUDIO** | SPEED | 20–1000 Hz |
| **AUDIO** with **PITCH FOLLOW** | RATIO | ×0.125, ×0.25, ×0.5, ×0.75, ×1, ×1.25, ×1.5, ×2, ×2.5, ×3, ×4, ×5, ×6, ×8 of the followed note |

- **SYNC** follows your DAW's tempo. While the transport runs, the LFO is locked to the song position, so it lines up
  with the bars every time you play. When the transport is stopped it keeps running at the tempo.
- **AUDIO** runs fast enough to roughen and buzz the sound. Aimed at **Seed**, an audio-rate LFO starts grains at
  that rate, which makes pitched, buzzy grain streams.
- **PITCH FOLLOW** follows the last MIDI note on the **PITCH FROM** channel, or the **ROOT** knob until a note
  arrives. The note stays until the next one; note-offs don't change it.
- While audio runs, a dot rides the chosen shape button to show where the LFO is in its cycle (not in AUDIO mode,
  which is too fast to follow).

**Stacking.** Several LFOs can be aimed at the same destination: they add up. Their total then goes through that
knob's second knob. An LFO aimed at one of the eight sound knobs does nothing while the second knob is at 0.

Aiming an LFO at TIME, PITCH, SIZE or SHAPE also changes what their second knob does (see
[The second knobs](#the-second-knobs-random-drift-filter-and-lfo-depth)).

**Seed and Freeze** have no second knob:

- An LFO aimed at **Seed** "works like the SEED input": it's high while its wave is above the middle, and each rise
  is a pulse. In grain mode each pulse can start a grain (see
  [When something plays the SEED input](#when-something-plays-the-seed-input)); in delay mode the pulses set the
  clock.
- An LFO aimed at **Freeze** holds the buffer while its wave is high ("on while the wave is high"). FREEZE is on while
  the button is on or the LFOs say so.

With several LFOs on Seed or Freeze, it's their total that counts. A square wave gives the clearest on and off.

The LFOs can't modulate each other.

## Randomizing

| Button | What it changes |
|---|---|
| **Randomize all** (top bar) | The eight sound knobs, their eight second knobs and all twelve LFOs. |
| **Randomize LFOs** (LFO bar) | All twelve LFOs. |
| Dice on an LFO | That LFO. |

The random settings are kept musical: delay mode about one time in six, **PITCH** on one of its notches (0, ±7, ±12,
+4 or +3 semitones), **DRY / WET** at 40 % or more, **FEEDBACK** and **REVERB** at 60 % or less, the second knobs
moderate (Pitch's the least), and the LFOs mostly slow (audio rate about one time in six). Nothing randomizes
**SEED MODE**, **QUALITY**, **BUFFER**, **INPUT**, **OUTPUT**, **ROOT**, the MIDI channels or FREEZE.

Randomizing changes your settings straight away. If you like what you have, save it as a preset in your DAW first.
Droplets has no preset browser of its own.

## Using Droplets in your DAW

### Insert or send

- **On an insert** (directly on a track), use **DRY / WET** to set the mix.
- **On a send / return or aux bus**, set **DRY / WET** fully right, so the return carries only Droplets' sound and
  your DAW's send level sets the mix.
- **REVERB** works on Droplets' whole output, so on an insert it adds reverb to the dry sound too, even with DRY /
  WET fully left. The lo-fi qualities colour the dry sound as well (see
  [Recording quality](#recording-quality)).
- Droplets delays the sound by about 2.5 ms and tells your DAW, which lines the track up with the others. Worn
  Cassette's wobble adds a wandering delay of up to 5 ms on top, which isn't reported.

### Sending MIDI to Droplets

Droplets works as a plain audio effect. MIDI is only needed for Pitch Follow and for playing SEED from notes.

- **Logic Pro, as a plain effect:** put Droplets in an Audio FX slot (**Audio Units > alittlesound > Droplets**).
- **Logic Pro, with MIDI:** make a software instrument track and choose Droplets in its Instrument slot
  (**AU MIDI-controlled Effects > alittlesound > Droplets**). Choose the audio to process in the **Side Chain** menu
  at the top of the Droplets window. Notes on that track then reach Droplets.
- **Ableton Live:** use the VST3 version (Live sends no MIDI to Audio Unit effects). Put Droplets on an audio track.
  On a MIDI track, set **MIDI To** to that audio track, then to Droplets, and arm the MIDI track or set its
  **Monitor** to **In**.
- **Bitwig Studio and Reaper:** notes on the same track reach Droplets.

## MIDI

Droplets listens to MIDI notes; it doesn't respond to other MIDI CCs, and it has no MIDI learn. You can still
control any of its settings from a controller with your DAW's own automation or controller mapping.

| What | Set with | What it does |
|---|---|---|
| Pitch Follow note | **PITCH FROM** (default: Any channel) | Each note-on sets the note that LFOs with PITCH FOLLOW follow. The last note stays until the next one. |
| SEED | **SEED FROM** (default: Off) | Notes play the SEED input: it's high while any note is held, and each new note starts it again. Grain mode: each note can start a grain (in LATCHED mode, DENSITY then works as a divider or chance). Delay mode: the notes set the clock. Placed where the note falls in the audio. |

- Turning **SEED FROM** on counts as something in the SEED input, so DENSITY changes job (see
  [When something plays the SEED input](#when-something-plays-the-seed-input) and [Delay mode](#delay-mode)).
- All Notes Off (CC 123) and All Sound Off (CC 120) on the SEED channel let go of the held notes.
- Velocity is ignored. Use different channels for PITCH FROM and SEED FROM to keep pitches and seeds apart.

## Tips

- **Shimmer cloud:** grain mode, SIZE around 70 %, SHAPE on the bell, PITCH +12 st, FEEDBACK 40 %, REVERB 50 %,
  DRY / WET around 40 %.
- **Reverse swells:** turn SIZE left of a third for long reversed grains, SHAPE towards the slow swell, and DENSITY a
  little left of noon.
- **Rhythmic grains from a MIDI clip:** set **SEED MODE** to GATED and DENSITY to noon, set **SEED FROM**, and
  program notes: each one plays a grain.
- **Tempo-locked delay:** in delay mode, aim a **SYNC** Square LFO at **Seed** (1/4 or 1 bar), then pick the echo
  rhythm with DENSITY (clock ratio) and TIME.
- **Tape echo:** delay mode, **Worn Cassette**, FEEDBACK around 50 %, a little negative FILTER (the Size second knob)
  and a touch of DRIFT on PITCH.
- **Frozen stutter:** in delay mode, click FREEZE and move TIME to jump between slices of the buffer, or aim a slow
  S&H LFO at Time.
- **More time to play with:** choose **Mono** for twice the buffer, or **Worn Cassette** for 16 seconds (32 in mono).

## Troubleshooting

**Droplets is silent for a moment after I change the quality or the buffer.**
Both empty the buffer; the sound fades back in as new audio is recorded. They also turn FREEZE off.

**DENSITY's label and readout changed to "divider ‹ › chance" or "clock ratio".**
Something is playing the SEED input: an LFO aimed at Seed, or **SEED FROM** set to a channel. Set the LFO's
destination elsewhere or SEED FROM to Off to get the grain rate back. In delay mode, GATED also gives "clock ratio".

**I pressed SEED and the grains stopped.**
Pressing SEED in LATCHED mode switches to GATED, as on the original module. Click **LATCHED** to get the steady
stream back.

**There's reverb even with DRY / WET fully left.**
REVERB works on the whole output. Turn REVERB down to 0 % for a fully dry sound.

**An LFO isn't moving its knob.**
Check its number square under the knob. Outlined means the second knob is at 0: turn it away from noon. Grey means
the LFOs for that knob are switched off in the LFO bar: click the name to switch them on. Also check the LFO's
AMOUNT isn't at 0 %.

**MIDI notes don't change the pitch.**
PITCH FROM notes only set the note that audio-rate LFOs with PITCH FOLLOW follow. Use the PITCH knob to transpose.

**Droplets doesn't get MIDI in Ableton Live.**
Use the VST3 version, and route a MIDI track to it with **MIDI To** (see
[Sending MIDI to Droplets](#sending-midi-to-droplets)).

**FREEZE and my frozen sound are gone when I reopen the project.**
The recording isn't saved with the project, so Droplets always starts with an empty buffer and FREEZE off.

**The sound keeps getting louder and messier.**
FEEDBACK is too high. Turn it down, or lower INPUT.

**The sound drops out for 2 seconds every 30 seconds.**
Droplets is in demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/droplets/manual/>, with a PDF to
download.

For help with Droplets, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Droplets is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Droplets uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Droplets is an independent project, inspired by an open-source Eurorack granular
processor module, and is not made, approved or supported by the module's makers.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
