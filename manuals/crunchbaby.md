# CrunchBaby 1.2.1

*User manual · alittlesound studios*

![The CrunchBaby editor](images/CrunchBaby.png)

CrunchBaby is a four-voice drum machine with its own step sequencer. Each voice can play any of nine drum engines,
then runs through a gritty Polivoks-style filter, drive and pan, with a send to a stereo BBD-style delay. An opto
compressor and a master drive glue the mix together. It is inspired by the Erica Synths Pērkons HD-01 drum machine,
but it isn't made, approved or supported by Erica Synths.

## At a glance

- **Kind:** instrument (drum machine), stereo out.
- **Formats:** VST3, Audio Unit and CLAP on macOS; VST3 and CLAP on Windows.
- **Four voices**, each able to play any of **nine engines**, each engine with **three modes**.
- Per voice: **Tune**, **Decay**, two engine controls, **Cutoff** with an **LP / BP / HP** filter, **Drive**,
  **Send**, **Pan**, **Level**, mute and solo.
- **Stereo BBD delay** (free or synced), **opto compressor** with a voice 1 sidechain, **master** volume and drive.
- **Eight LFOs**, each aimed at any knob of any voice, with live display on the knobs.
- **Sequencer:** 4 tracks × 64 steps × 16 patterns, with per-step velocity, note, probability, ratchets,
  micro-timing and two parameter locks; per-track length, play mode and Euclidean generator; shuffle.
- Follows your DAW's song position, tempo and loops; or play the voices from MIDI notes 36–39.
- **Drag patterns into your DAW** as MIDI clips, or export them as .mid files (full version).
- Every knob has its own **MIDI CC**.
- Dice buttons for new sounds, beats, LFOs, delay and compressor settings; **Init all**.
- Window sizes 75 %, 100 %, 150 % and 200 %.

## Installing

CrunchBaby runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `CrunchBaby-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS
    opens it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `CrunchBaby.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `CrunchBaby.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `CrunchBaby.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if CrunchBaby doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `CrunchBaby-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `CrunchBaby.vst3` | `C:\Program Files\Common Files\VST3` |
    | `CrunchBaby.clap` | `C:\Program Files\Common Files\CLAP` |

    `CrunchBaby.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

CrunchBaby is an instrument: load it on an instrument (MIDI) track.

## Licence key and demo mode

CrunchBaby is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **CrunchBaby** title at the top left, where the version number is, and the sound goes quiet
for 2 seconds every 30 seconds, with short fades so it doesn't click.

**Drag MIDI** and **Export MIDI…** are part of the full version. In demo mode, pressing either one opens the
licence panel instead ("Drag MIDI and Export MIDI are part of the full version. Enter your licence key to use
them.").

### Entering your key

1. Buy CrunchBaby on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **CrunchBaby** title at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. CrunchBaby checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of CrunchBaby in your projects.

After that, CrunchBaby works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move CrunchBaby to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the CrunchBaby key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load CrunchBaby on an instrument track and press play in your DAW. Pattern 1 already has a simple beat on the
    default kit (a Fold Drum kick, a Complex Drum, a Resonant Snare and a Noise Hat), so you hear it straight away.
2. Click a voice's big number (**1** to **4**) to hear that voice on its own, even with the DAW stopped.
3. Turn **Tune**, **Decay** and the two engine knobs under it. Try the three **MODE** buttons, then pick another
    engine from the menu at the top of the voice.
4. In the sequencer, click steps to turn them on or off. Drag along a row to paint several at once.
5. Turn up a voice's **Send** and play with the **BBD DELAY**'s **Feedback** and **Time**.
6. Turn the **OPTO COMP**'s **Amount** up from **Off** and lower **Threshold** until the **GR** meter moves.
7. For quick ideas, click a dice button: the one at the top of a voice for a new sound, the red one for a new beat,
    **All sounds** or **All beats** for all four.
8. When you like a pattern, press **Drag MIDI** and drag it onto a MIDI track in your DAW (full version).

## The panel

The editor has a top bar, four voice panels, the delay, compressor and master on the right, the sequencer and the
pattern bank below, and the LFO drawer along the bottom.

General handling:

- **Knobs:** drag up or down. Hold **Shift** for fine steps. Double-click to go back to the default.
- **Value boxes** (the dark boxes in the sequencer): drag up or down (**Shift** for fine steps) or use the mouse
  wheel. Double-click to go back to the default. Boxes with a list (**Mode**, **Length**, **Ratchet**, **Lock 1**,
  **Lock 2**) also open the list when you click them.
- **Tooltips:** hold the mouse over a control to see what it does. A knob's tooltip also shows its MIDI CC number.
- The value under each knob shows what it means for the current engine: a note name, Hz, ms, dB or %.

### Top bar

| Control | What it does |
|---|---|
| **CrunchBaby** (the name) | Opens the licence panel. The version number shows next to it, or the **DEMO** badge in demo mode. |
| **PATTERN** ‹ 1 › | The pattern you're editing. The arrows step through patterns 1–16 (from 16 they go round to 1). Choosing a pattern also queues it to play next (see [Patterns](#patterns)). |
| **RUN WITH DAW** **On** / **Off** | **On** (default): the sequencer plays whenever your DAW plays. **Off**: the sequencer stays still and the voices play only from MIDI notes 36–39. |
| **Init all** | Puts everything back to the start: all sounds, the LFOs, delay, compressor, master and all 16 patterns (emptied, 16 steps long). Click once and the button reads **Sure? Click**; click again within 3 seconds to confirm. The window size and the LFO drawer stay as they are. |
| **All sounds** (dice) | A new sound on all four voices. |
| **All beats** (red dice) | A new beat on all four tracks of the pattern you're editing. |
| **Export MIDI…** | Saves the pattern you're editing as a MIDI file (see [Patterns to MIDI](#patterns-to-midi)). |
| **Drag MIDI** | Press it and drag onto a track in your DAW to drop the pattern there as a MIDI clip. |
| **WINDOW** **75%** **100%** **150%** **200%** | The editor's size. At 100 % the window is 1200 × 624 points (1200 × 864 with the LFO drawer open). The size is saved with your project. |

### Voices 1–4

The four voice panels are the same. From top to bottom:

| Control | What it does |
|---|---|
| **1**, **2**, **3**, **4** (the voice number) | Click it to hear the voice (a hit at velocity 110). Works with the DAW stopped. |
| Engine menu | The voice's engine. Any engine works on any voice. A new engine takes over at the voice's next hit. See [The nine engines](#the-nine-engines). |
| Dice button (top right) | A new sound for this voice: a random engine, mode and filter type, with the knobs kept in ranges that give a usable drum (never silent, never a drone, the filter open enough to hear it). |
| **MODE** (three buttons) | The engine's three modes. Their names change with the engine. |
| Nine knobs | See the table below. |
| **FILTER** **LP** / **BP** / **HP** | The Polivoks-style filter type: low-pass, band-pass or high-pass. |
| **M** | Mute. A muted voice ignores the sequencer and MIDI notes. The same as **M** on its sequencer track. |
| **S** | Solo. When any voice is soloed, only soloed voices play. |
| Meter | The voice's level. |
| Red dice (bottom right) | A new beat for this voice's track, in the pattern you're editing. |

The nine knobs, in panel order (the second row's first two knobs are named by the engine, see below):

| Knob | Range | Default (voices 1/2/3/4) | What it does |
|---|---|---|---|
| **Tune** | depends on the engine (see below) | 30 / 55 / 45 / 70 % | The pitch of the drum. Pitched engines show a note name and cents (Hz above 4 kHz); Noise Hat shows a shift in octaves. |
| **Decay** | depends on the engine (see below); top: **Drone** | 55 / 30 / 40 / 15 % | How long the hit lasts (the time to fall by 60 dB). Turned fully up it reads **Drone**: the voice holds while a MIDI note is held and dies away in about 0.35 s once you let go. A drone started by the sequencer keeps going until the voice's next hit or until the DAW stops. |
| **Param 1** | 0–100 % | 60 / 25 / 50 / 40 % | The engine's first control (named on the panel: **Pitch env**, **Tone**, **Reverb**, **Noise tone** or **Timbre**). |
| **Param 2** | 0–100 % (Attack: 0.4–300 ms) | 35 / 60 / 65 / 30 % | The engine's second control (**Fold**, **Wave pos**, **FM**, **Noise decay**, **Filter** or **Attack**). |
| **Cutoff** | 20 Hz – 20 kHz | 2.5 kHz / 893 Hz / 159 Hz / 1.3 kHz | The filter's cutoff (or centre, in BP). |
| **Drive** | 0–100 % | 30 / 15 / 45 / 10 % | Distortion after the filter, up to 30 dB of gain into a soft curve that adds even and odd harmonics. The level is compensated, so a driven voice stays about as loud as a clean one. At 0 the voice is completely clean. |
| **Send** | 0–100 % | 20 / 35 / 50 / 25 % | How much of the voice goes to the BBD delay. The send is taken after the pan, so the echoes start on the same side as the voice. |
| **Pan** | L50 – C – R50 | C / L12 / R10 / C | Equal-power pan. |
| **Level** | −inf to 0 dB | −3.9 / −6.2 / −5.0 / −8.9 dB | The voice's volume. |

Velocity (from the sequencer's **Vel** or from MIDI notes) covers 20 dB: soft hits are clearly softer, without a
dead zone at the bottom.

Knob changes glide over a few milliseconds, so turning or automating them doesn't click. A new hit fades out the
last one over 2 ms for the same reason.

### The Polivoks-style filter

Each voice has a 12 dB/octave state-variable filter modelled on the Polivoks's: its integrators run out of speed on
loud signals, so it bites harder and gets grittier the harder it's driven. The resonance is fixed (there is no
resonance knob). Choose **LP**, **BP** or **HP** under the knobs and set the frequency with **Cutoff**. The
filter comes before **Drive**.

### BBD DELAY

A stereo delay made of two bucket-brigade-style lines. As on a real BBD, the longer the time, the darker the echoes.
The clocks drift slowly (at a different speed on each side), and when you change the time the repeats bend in
pitch as they glide to the new time. The voices reach it through their **Send** knobs; its echoes are added to the
mix before the compressor.

| Control | Range | Default | What it does |
|---|---|---|---|
| **Free** / **Sync** | | **Sync** | **Free**: **Time** in milliseconds. **Sync**: **Time** in note values at the DAW's tempo. |
| **Time** | Free: 10 ms – 2.6 s. Sync: 1/32, 1/16T, 1/16, 1/8T, 1/16D, 1/8, 1/4T, 1/8D, 1/4, 1/2T, 1/4D, 1/2, 1 bar | 1/8D | The delay time. In Sync, times longer than 2.6 s (for example **1 bar** below 92 BPM) are held to 2.6 s. |
| **Feedback** | 0–100 % | 45 % | How much of the echo comes back. Near the top the repeats build up and run away; they are soft-clipped, so they never blow up. |
| **Width** | 0–100 % | 70 % | 0: both sides take the mono sum, together. Turned up, each side takes its own side of the sends, the right a little later than the left, and some of each side's repeats cross over to the other. |
| **Tone** | 0–100 % | 50 % | Darker to brighter echoes. |
| **Return** | 0–100 % | 60 % | The level of the echoes in the mix. |
| Dice | | | New delay settings. |

### OPTO COMP

A stereo-linked optical compressor on the mix (all four voices and the delay's echoes). It has a soft knee, an
attack of about 10 ms and a two-stage release: quick at first, then slow, and the longer and harder it has been
compressing, the more of its release is the slow part.

| Control | Range | Default | What it does |
|---|---|---|---|
| **Key** **Mix** / **V1** | | **Mix** | What the compressor listens to. **Mix**: what it compresses. **V1**: voice 1 drives it (a sidechain), so voices 2–4 and the delay duck under voice 1. Voice 1 keys the compressor even when it's muted, so you can use a muted voice 1 as a silent pump trigger. |
| **V1 comp** | on / off | on | With **Key** on **V1**: whether voice 1 itself goes through the compressor. Off, voice 1 stays clear of it and only the rest ducks. (With **Key** on **Mix**, voice 1 is always compressed with the rest.) |
| **Threshold** | 0 to −36 dB | −14.4 dB | The level where compression starts. |
| **Release** | 20 ms – 1.2 s | 84 ms | The quick part of the release, and how much the cell "remembers". Turned down, it lets go fully between hits, so it pumps; turned up, it smooths into glue. |
| **Amount** | **Off**, 1:1 – 10:1 | **Off** | The ratio. Fully down the compressor is off. |
| **Gain** | −6 to +18 dB | 0.0 dB | Make-up gain after the compressor. |
| **GR** meter | 0–20 dB | | How much the compressor is turning the mix down. |
| Dice | | | New compressor settings. |

### MASTER

| Control | Range | Default | What it does |
|---|---|---|---|
| **Volume** | −inf to +6 dB | 0.0 dB | The output level. |
| **Drive** | 0–100 % | 0 % | Saturation on the whole mix, after the compressor, blended in as you turn it up. |
| **L** / **R** meters | −48 to +6 dB | | The output level; the line marks 0 dB, and the bar turns red above it. |

### SEQUENCER

The sequencer has four tracks, one per voice, and up to 64 steps each. It is described in full in
[The sequencer](#the-sequencer). On the panel:

- The heading shows the pattern you're editing (**SEQUENCER · PATTERN 1**).
- **Track 1** (to **4**) names the track that **Euclid** and **Rotate** work on: the track of the selected step.
- **Euclid**, **Rotate**, **Shuffle**, **Copy**, **Paste** and **Clear** along the top.
- One row per track: its number and engine, **Mute**, **Mode** (play mode), **Length** and a red dice.
- The step grid.
- The selected step's settings along the bottom (**STEP 1 · VOICE 1**, **Vel**, **Note**, **Prob**, **Ratchet**,
  **Chance**, **Shift**, **Lock 1**, **Lock 2**).

### PATTERNS

Sixteen pattern buttons. See [Patterns](#patterns).

### LFOs drawer

The bar along the bottom holds the **LFOs** button, which opens and closes the drawer with the eight LFOs (the window
grows to make room), the chips of the knobs the LFOs move, and **All LFOs**. See [LFOs](#lfos).

## The nine engines

Every engine uses **Tune**, **Decay**, **Param 1** and **Param 2**; the knobs under the first row take the engine's
own names for Param 1 and Param 2. The **MODE** buttons show short names (in brackets below, where they differ).

| Engine | Modes | Param 1 | Param 2 | Tune range | Decay range |
|---|---|---|---|---|---|
| Fold Drum | No transient (None), Noise transient (Noise), Pulse transient (Pulse) | Pitch env | Fold | 20 Hz – 1.8 kHz | 0.1 – 12 s |
| Wavetable Drum | Wavetable 1, 2, 3 (Table 1, 2, 3) | Pitch env | Wave pos | 20 Hz – 2.6 kHz | 0.1 – 12 s |
| Resonant BD | Soft, Punch, Boom | Tone | FM | 20 – 905 Hz | 0.1 – 12 s |
| Complex Drum | Sine, Triangle, Square | Pitch env | FM | 30 Hz – 2.7 kHz | 0.06 – 9 s |
| Resonant Snare | Noise LP, Noise BP, Noise HP | Tone | Noise decay | 80 Hz – 1.3 kHz | 0.06 – 7.2 s |
| Slap | Retrig 1, 2, 3 | Reverb | Filter | 300 Hz – 4.8 kHz | 0.06 – 7.2 s |
| Resonant Tom | Flat, Drop, Deep drop (Deep) | Noise tone | FM | 40 Hz – 1.3 kHz | 0.06 – 7.2 s |
| Noise Hat | White noise (White), Pulse stack (Pulse), Crush | Reverb | Attack | −1.5 to +1.5 octaves | 0.02 – 5 s |
| Digital Noise | LFSR, Short loop (Short), Crackle | Timbre | Attack | 200 Hz – 51 kHz (the noise clock) | 0.02 – 5 s |

### Fold Drum

A sine wave whose pitch starts high and drops, driven into a wavefolder. The folding eases off as the hit dies, so
the tail is rounder than the start.

- **Pitch env:** how high the pitch starts (up to four octaves above **Tune**) and how slowly it falls.
- **Fold:** how hard the sine is driven into the folder, from a clean sine to a bright, buzzy fold.
- **Modes:** a transient that goes through the folder with the sine: **None**, a burst of filtered noise
  (**Noise**) or a single click (**Pulse**).

### Wavetable Drum

Plays a wave from one of three tables of eight waves, with a pitch drop. At the start of the hit the wave is where
**Wave pos** puts it, and it slides back towards the first wave of the table as the hit dies.

- **Pitch env:** how high the pitch starts (up to three octaves up) and how slowly it falls.
- **Wave pos:** the position in the table.
- **Modes:** the table. **Table 1** runs from nearly a sine to a bright, saw-like wave. **Table 2** is a fundamental
  plus a formant that climbs through the harmonics. **Table 3** has stepped and pulse-like waves.

### Resonant BD

A resonant filter tuned to the drum, struck by a short pulse and a click, ringing for the decay time. Its pitch
drops from above at the hit.

- **Tone:** the click at the start, from a dull thump to a bright, louder tick.
- **FM:** modulates the drum's frequency with a sine, bending the body into a boing or a growl.
- **Modes:** the pitch drop: **Soft** (a small drop), **Punch** (a fast, deep drop), **Boom** (a slower, deeper sweep).

### Complex Drum

A carrier wave phase-modulated by a sine, with a pitch drop. The modulation dies away faster than the drum.

- **Pitch env:** how high the pitch starts (up to three and a half octaves up) and how slowly it falls.
- **FM:** turns up the modulation and moves the modulator's frequency with it, from half the carrier's to 3.5 times
  it, through inharmonic, metallic ratios on the way.
- **Modes:** the carrier's shape: **Sine**, **Triangle** or **Square**.

### Resonant Snare

Two resonant filters a little over a fifth apart (the shell), struck together, plus noise (the wires) with its own
decay.

- **Tone:** the balance from shell to wires, and a brighter noise filter.
- **Noise decay:** how long the wires ring, 30 ms to 0.5 s.
- **Modes:** the noise filter: low-pass (**Noise LP**), band-pass (**Noise BP**) or high-pass (**Noise HP**).

### Slap

A clap: noise through a band-pass filter (set by **Tune**) comes in quick bursts, then the last burst rings on for
the decay time. Each hit nudges the spacing a little at random, so no two claps are quite the same.

- **Reverb:** a small built-in reverb, both more of it and longer (about 0.5 to 2 s) as you turn it up.
- **Filter:** a low-pass after the band-pass, from dull to bright.
- **Modes:** the space between the bursts: **Retrig 1** four tight ones, **Retrig 2** four loose, uneven ones,
  **Retrig 3** three slow ones.

### Resonant Tom

A resonant filter struck by a burst of noise, with an optional pitch drop.

- **Noise tone:** the colour of the noise burst, a little of which is heard too.
- **FM:** modulates the drum's frequency with a sine at half its pitch: a growl under the note.
- **Modes:** **Flat** (no drop), **Drop** (a pitch drop), **Deep** (a long sweep, the classic synth tom).

### Noise Hat

Noise through a high-pass and a band-pass filter, both moved by **Tune**.

- **Reverb:** the small built-in reverb, as on Slap.
- **Attack:** how fast the hit fades in, 0.4 ms to 300 ms. Long settings give swelling, reversed-sounding hats.
- **Modes:** the source: **White** noise, **Pulse** (a stack of five pulse waves at unrelated pitches, for a metallic
  hat) or **Crush** (noise held and stepped down to a few levels, at a rate **Tune** sets).

### Digital Noise

A digital noise source.

- **Tune:** in **LFSR** and **Short**, the clock of the noise generator; in **Crackle**, how dense the clicks are.
- **Timbre:** from the raw 1-bit output to a smoother, darker reading.
- **Attack:** how fast the hit fades in, 0.4 ms to 300 ms.
- **Modes:** **LFSR** (a long loop: hiss), **Short** (a 127-step loop: pitched and metallic), **Crackle** (sparse
  random clicks).

## The sequencer

### Steps, tracks and the grid

Each pattern has four tracks, one per voice, and each step is a sixteenth note. A track can be 1 to 64 steps long;
the grid shows as many columns as the pattern's longest track, in groups of 16.

How the grid reads:

| You see | It means |
|---|---|
| Dark step | On. The lighter it is, the softer its velocity. Steps on a muted track are faded. |
| Short ticks at the top left | A ratchet. |
| Small corner triangle at the top right | Probability below 100 %. |
| Aqua dot at the bottom | A parameter lock. |
| White outline | The step playing now. |
| Red outline | The selected step (its settings are shown below the grid). |
| Dimmed step | Past the end of that track's length; it doesn't play. |

Editing:

- **Click** a step to turn it on or off. It also becomes the selected step.
- **Drag** along a row to paint: every step you pass gets the same state as the first one you clicked.
- **Alt-click** (Option-click on a Mac) a step to select it without turning it on or off.

### Track rows

To the left of each row:

| Control | Range | Default | What it does |
|---|---|---|---|
| Number and engine name | | | Which voice the track plays. |
| **Mute** (**M**) | | off | Mutes the track. The same switch as the voice's **M**. |
| **Mode** (arrow) | Forward →, Reverse ←, Ping-pong ↔, Random ? | Forward | The play mode. Click for the list. **Random** picks a step of the track at random each sixteenth. |
| **Length** | 1–64 steps | 16 | The track's length. Click for the list, or drag or use the wheel. Tracks of different lengths drift against each other for polyrhythms. |
| Red dice | | | A new beat for this track (see [Randomizers](#randomizers-and-init-all)). |

Track settings (length, play mode, Euclid) belong to each pattern.

### The selected step

The strip under the grid (**STEP 5 · VOICE 2**, for example) shows the selected step's settings. You can set them
on a step that is off too; they apply when it's on.

| Box | Range | Default | What it does |
|---|---|---|---|
| **Vel** | 1–127 | 100 | Velocity: how hard the hit is. |
| **Note** | −24 to +24 semitones | 0 | Transposes the hit. On pitched engines it moves the pitch; on Noise Hat its tone and on Digital Noise its clock. |
| **Prob** | 0–100 % | 100 % | The chance the step plays. The rolls change every time round, also when your DAW loops. |
| **Ratchet** | **Off**, ×2 – ×8 | **Off** | Plays the step as 2 to 8 evenly spaced hits within its sixteenth. |
| **Chance** | 0–100 % | 100 % | The chance the ratchet happens; otherwise the step plays one hit. Greyed out while **Ratchet** is **Off**. |
| **Shift** | −12 to +12 | 0 | Micro-timing, in 24ths of a step: up to half a step early (−) or late (+). |
| **Lock 1** | **None**, Tune, Decay, Param 1, Param 2, Cutoff, Drive, Send, Pan, Level | **None** | A parameter lock: the knob this step sets for its hit. |
| **=** (after Lock 1) | 0–127 | 64 | The value it sets: 0 is the knob fully left, 127 fully right. Greyed out while the lock is **None**. |
| **Lock 2**, **=** | as Lock 1 | **None**, 64 | A second lock. |

How locks behave: when a step with a lock plays, the locked knob jumps to the lock's value for that hit and stays
there until the voice's next hit from the sequencer. The knob on the panel doesn't move. LFOs aimed at that knob
still move it on top of the lock. A MIDI note into CrunchBaby plays with the knobs as they are on the panel.

The hint **drag · wheel · dbl-click** at the right of the strip is a reminder of how to set the boxes.

### Euclid and Rotate

**Euclid** and **Rotate** work on the selected track (the one named **Track 1** to **Track 4** in the header; select
a step in another row to switch).

| Box | Range | Default | What it does |
|---|---|---|---|
| **Euclid** | **Off**, 1–64 hits | **Off** | Spreads this many hits as evenly as possible over the track's length and writes them into its steps. |
| **Rotate** | 0–63 | 0 | Turns the Euclidean pattern round by this many steps. |

Euclid only switches steps on and off: each step's velocity, probability, ratchet and locks stay. When you change
the track's **Length** while Euclid is on, the hits are spread again over the new length. You can still click steps
by hand afterwards. Setting **Euclid** back to **Off** leaves the steps as they are. A beat dice sets Euclid to
**Off**.

### Shuffle

**Shuffle** (0–100 %, default 0 %) makes every second sixteenth come later. At 100 % it comes a third of a step
late: a full triplet swing. It applies to all four tracks. Shuffle can be automated from your DAW.

### Copy, Paste and Clear

| Button | What it does |
|---|---|
| **Copy** | Marks the pattern you're editing as the one to copy. |
| **Paste** | Copies the marked pattern, as it is at that moment, over the pattern you're editing: all steps and track settings. |
| **Clear** | Empties the pattern you're editing: all steps off and reset, and every track back to 16 steps, forward, Euclid off. There's no confirmation and no undo, so copy it to a spare pattern first if in doubt. |

### Patterns

CrunchBaby holds 16 patterns, saved with your project. In the **PATTERNS** bank:

- Patterns with steps in them are drawn solid; empty ones are faded.
- The pattern playing is dark.
- A queued pattern has a dashed outline.

Click a pattern (or use the **PATTERN** arrows in the top bar) to choose it. It becomes the pattern you edit at
once, and it plays **next**: it takes over when the playing pattern comes round to its start (after its longest
track). With the DAW stopped it takes over at once. While a pattern is queued the grid shows the queued pattern,
and the white play outline appears only on the pattern that is playing.

To make a song, drag patterns into your DAW one after another as MIDI clips (see below), or switch patterns live.

### Run with DAW, song position and loops

With **RUN WITH DAW** on **On** the sequencer plays whenever your DAW's transport runs. It doesn't count along on
its own: it works out every step from the DAW's song position and tempo. So:

- Step 1 of the pattern lands on the start of the song, and the pattern repeats from there, so 16 steps line up
  with each 4/4 bar.
- Starting playback in the middle of the song picks up at the right step.
- Tempo changes and loops (cycle) land exactly, and a hit on the loop's end isn't played twice. Probability and
  ratchet chance are rolled again on each pass of a loop.
- When a pattern change takes over mid-song, the new pattern starts from its step 1 at that point.
- When you stop the DAW, a queued pattern takes over, and droning voices let go.

With **RUN WITH DAW** on **Off** the sequencer stays still and CrunchBaby plays only from MIDI notes 36–39 (and
from clicks on the voice numbers). Use this when you play CrunchBaby from MIDI clips, such as patterns you have
dragged into your DAW.

### Patterns to MIDI

**Drag MIDI** and **Export MIDI…** turn the pattern you're editing into a MIDI clip: one pass through its longest
track, with the DAW's tempo and a 4/4 time signature. Voices 1–4 are on notes 36–39 (C1 to D#1 in Logic and Ableton
Live), so the clip plays CrunchBaby's voices when you put it on CrunchBaby's track.

- **Drag MIDI:** press the button and drag onto a MIDI or instrument track in your DAW. Put clips one after
  another for a song.
- **Export MIDI…:** saves a file (named "Crunch pattern 1.mid" and so on) where you choose. If the file can't be
  saved, CrunchBaby shows a message with its path and the reason. On a Mac, if it won't save to your Desktop,
  Documents or Downloads folder, save it somewhere else, such as your Music folder or an external drive. macOS's privacy settings can stop a plug-in from writing to those three folders. To allow it, go
  to **System Settings → Privacy & Security → Files and Folders** and allow your DAW.

What the clip holds: each step that is on, with its velocity, ratchets and **Shift** timing. Shorter tracks repeat
within the clip, and reverse and ping-pong tracks are written in their order. What it leaves out: **Prob** (every
step that is on is written), ratchet **Chance** (ratchets are always written), a random track's order (it's written
forward), **Note**, the locks and **Shuffle**.

When you play CrunchBaby from such clips, set **RUN WITH DAW** to **Off**, or the sequencer plays along with them.

Dragging and exporting are part of the full version: in demo mode, both buttons open the licence panel.

## LFOs

CrunchBaby has eight LFOs. Each moves one knob of one voice. Click **LFOs** at the bottom left to open the drawer;
click it again to close it. Whether the drawer is open is saved with your project.

### An LFO card

| Control | Range | Default | What it does |
|---|---|---|---|
| Number badge | | | Dark when the LFO is in use (it has a target), grey when not. |
| **LFO 1** … **LFO 8** dice | | | New settings for this LFO: a random voice and knob (Tune only rarely, and only a little), shape, rate and amount. |
| Scope | | | One cycle of the shape, with a dot where the LFO is now. |
| Shape buttons (seven icons) | Sine, Ramp, Triangle, Pulse, Double decay saw, Saw, Random | Sine | The LFO's shape. Hold the mouse over an icon for its name. **Random** takes a new random value at the start of each cycle and holds it. |
| **Rate** | Free: 0.05–20 Hz. Sync: 1/32 … 1 bar (as the delay's **Time**) | 0.74 Hz | The speed. |
| **Amount** | −100 to +100 % | +25 % | How far it moves the knob, as a share of the knob's whole travel, either side of where the knob is. Negative turns the shape upside down. |
| **Free** / **Sync** | | **Free** | Free in Hz, or synced to the DAW's tempo. Synced without **Retrig**, it follows the song position while the DAW plays, so it's always in the same place at the same point of the song. |
| **Retrig** | on / off | off | The LFO starts again at each hit of its voice (from the sequencer, MIDI or a click on the voice number). |
| **To** voice | V1–V4 | LFOs 1–2: V1, 3–4: V2, 5–6: V3, 7–8: V4 | The voice it moves. |
| **To** knob | **None**, Tune, Decay, Param 1, Param 2, Cutoff, Drive, Send, Pan, Level | **None** | The knob it moves. **None** switches the LFO off. |

All LFOs start with no target, so none of them moves anything until you choose a knob.

Several LFOs can aim at the same knob: their movements add up. A knob can't go past its ends.

### What the knobs show

A voice knob that an LFO moves shows it live:

- a faint **band** around the knob for how far the LFOs can reach,
- a white **dot** riding the ring where the LFOs (and the step's lock) put the knob now,
- small numbered squares next to the knob for the LFOs aimed at it.

The knob's pointer and value stay where you set them.

### The drawer bar's chips

The bar along the bottom shows a chip for each voice knob that has LFOs aimed at it, such as **V1 Cutoff 3**, with
the numbers of its LFOs. With no LFOs in use it reads "No LFOs in use yet · open the drawer and pick what each one
moves". You can see the chips with the drawer closed too.

Click a chip to switch the LFOs on that knob off; it turns grey and is struck through, and the knob's numbered
squares turn grey. Click it again to switch them back on. The LFOs keep their settings, so this is a quick way to
compare with and without modulation. The chips can be automated from your DAW.

**All LFOs** at the right of the bar gives all eight LFOs new settings.

## Randomizers and Init all

The dice buttons give you new material without touching anything else:

| Button | What it changes |
|---|---|
| Dice at the top of a voice | That voice's engine, mode, filter type and nine knobs, kept in usable ranges. |
| **All sounds** | The same for all four voices. |
| Red dice at the bottom of a voice, or on a track row | That track's beat in the pattern you're editing, in the style of the voice's engine: kicks lean on the beats, snares and claps on the backbeat, hats on the off-beats, with some accents, the odd ratchet and, except on kicks, the odd step with lower probability. Euclid is set to **Off**. The track's length and play mode stay. |
| **All beats** | The same for all four tracks. |
| Dice on an LFO card | That LFO. |
| **All LFOs** | All eight LFOs. |
| Dice on **BBD DELAY** | Free or Sync (mostly Sync), and all five delay knobs. |
| Dice on **OPTO COMP** | **Threshold**, **Release**, **Amount** and **Gain** (the **Key** and **V1 comp** switches stay). |

**Init all** (click twice within 3 seconds) puts every sound, LFO, delay, compressor and master setting back to
its default and empties all 16 patterns. It doesn't put back the starter beat in pattern 1.

## Using CrunchBaby in your DAW

### Logic Pro

Create a **Software Instrument** track and choose **AU Instruments > alittlesound > CrunchBaby** in its Instrument
slot. Press play: with **RUN WITH DAW** on, the sequencer follows Logic's transport, cycle and tempo. To play it
from a MIDI region instead, drag a pattern onto the track with **Drag MIDI** and set **RUN WITH DAW** to **Off**.

### Ableton Live

Drag CrunchBaby onto a MIDI track. It plays with Live's transport and follows the arrangement position and loop.
Drop **Drag MIDI** clips into the arrangement or into a clip slot on CrunchBaby's track, and set **RUN WITH DAW**
to **Off** while the clips play it.

### Bitwig Studio, Reaper and others

Load CrunchBaby (VST3 or CLAP) on an instrument track. It works the same way: the sequencer follows the host's
transport, or MIDI notes 36–39 play the voices.

Every knob and switch (but not the sequencer's steps) can be automated, and everything, including all 16 patterns,
the window size and whether the LFO drawer is open, is saved with your project.

## MIDI

### Notes

MIDI notes 36–39 (C1 to D#1 in Logic and Ableton Live) play voices 1–4 on any MIDI channel, and the velocity sets
how hard each hit is. Other notes are ignored, and so are notes for a muted (or soloed-away) voice. A note-off lets
go of a voice whose **Decay** is set to **Drone**. When **RUN WITH DAW** is off, the sequencer stays still and the
voices play only from these notes. CC 120 (All Sound Off) and CC 123 (All Notes Off) let go of every voice, so
droning voices die away.

### Knobs by MIDI CC

Every knob on the panel has its own MIDI CC number. A value of 0 turns the knob fully left and 127 fully right.
Hold the mouse over a knob to see its CC number.

- Send CCs on **MIDI channel 1**. The AU and CLAP versions accept any channel, but VST3 hosts pass on channel 1
  only.
- A CC moves the knob straight away, and the panel follows. Your DAW records the CC in the MIDI region, not as
  plug-in automation.
- LFOs and step locks still act on top of a knob that a CC has moved, just as they do when you turn it by hand.
- The map leaves out numbers that hosts or the MIDI standard use for other things: 0–11 (bank select, mod wheel,
  data entry, volume, pan, expression), 32–39, 63–69 (pedals), 96–101 (RPN/NRPN) and 120–127. That means Logic's
  volume and pan handling (CC 7 and 10) never touches CrunchBaby.

#### Voices

| Knob | Voice 1 | Voice 2 | Voice 3 | Voice 4 |
|---|---|---|---|---|
| Tune | 12 | 21 | 40 | 49 |
| Decay | 13 | 22 | 41 | 50 |
| Param 1 | 14 | 23 | 42 | 51 |
| Param 2 | 15 | 24 | 43 | 52 |
| Cutoff | 16 | 25 | 44 | 53 |
| Drive | 17 | 26 | 45 | 54 |
| Send | 18 | 27 | 46 | 55 |
| Pan | 19 | 28 | 47 | 56 |
| Level | 20 | 29 | 48 | 57 |

Param 1 and Param 2 do a different job on each engine (see [The nine engines](#the-nine-engines)). Their CC numbers
stay the same whichever engine is loaded.

#### Delay, compressor and master

| Section | Knob | CC |
|---|---|---|
| BBD delay | Time | 58 |
| | Feedback | 59 |
| | Width | 60 |
| | Tone | 61 |
| | Return | 62 |
| Opto comp | Threshold | 70 |
| | Release | 71 |
| | Amount | 72 |
| | Gain | 73 |
| Master | Volume | 74 |
| | Drive | 75 |

#### LFOs

| | LFO 1 | LFO 2 | LFO 3 | LFO 4 | LFO 5 | LFO 6 | LFO 7 | LFO 8 |
|---|---|---|---|---|---|---|---|---|
| Rate | 102 | 103 | 104 | 105 | 106 | 107 | 108 | 109 |
| Amount | 110 | 111 | 112 | 113 | 114 | 115 | 116 | 117 |

Switches, menus, buttons and value boxes (engine, mode, filter type, mute, solo, delay sync, compressor key, LFO
shape, **Shuffle** and so on) have no CC. Many of them can still be automated from your DAW.

## Tips

- **Pumping without hearing the pump:** set **Key** to **V1**, put a four-on-the-floor on voice 1 and mute it. The
  muted voice 1 still ducks the other voices and the delay. Turn **Release** down for a hard pump.
- **Melodic drums:** put **Lock 1** on **Tune** on a few steps of a voice, with different values (or use **Note**),
  for a bassline from a kick or a tom fill that changes pitch.
- **Polyrhythms:** set the tracks to different lengths (for example 16, 12, 7 and 5) and let them drift.
- **Fills:** give a step **Ratchet ×4** and **Chance** around 30 % for an occasional roll.
- **Ghost notes:** add steps with low **Vel** and **Prob** around 50 % between the main hits.
- **Dub delay:** **Sync** at **1/8D**, **Feedback** high, and an LFO on a voice's **Send** with **Retrig** on.
- **Moving hats:** aim an LFO at the Noise Hat's **Decay** or **Cutoff**, synced to **1 bar**.
- **Grit:** the filter bites harder on a loud, bright engine sound (a high **Fold**, for example). Add some voice
  **Drive** after it for more grit, then tame it with the master **Volume**.
- **A/B the modulation:** click the chips in the drawer bar to switch LFOs off and on without losing their settings.

## Troubleshooting

**I press play but hear nothing.**
Check that **RUN WITH DAW** is **On**, that the pattern has steps (pattern buttons with steps are solid), and that
no voice is muted or another one soloed. Click a voice number: if you hear it, the sound is fine. Check each voice's
**Level** and **Cutoff** (a high cutoff in **HP** or a low one in **LP** can hide a voice), and the master
**Volume**.

**The sound drops out for 2 seconds now and then.**
That's the demo. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Drag MIDI or Export MIDI opens the licence panel.**
Drag MIDI and Export MIDI are part of the full version. Enter your licence key (see
[Licence key and demo mode](#licence-key-and-demo-mode)).

**An exported MIDI file won't save (Mac).**
macOS's privacy settings can stop a plug-in from writing to your Desktop, Documents and Downloads folders. Save it
somewhere else, such as your Music folder or an external drive, or go to **System Settings → Privacy & Security →
Files and Folders** and allow your DAW.

**The beat plays twice, or doubles.**
You're playing CrunchBaby from a MIDI clip while its sequencer runs too. Set **RUN WITH DAW** to **Off**, or mute
the clip.

**I clicked a pattern but the old one keeps playing.**
A new pattern waits for the playing one to come round to its start (its dashed outline shows it's queued). With a
64-step track that can take four bars.

**A voice never stops.**
Its **Decay** is turned fully up (**Drone**). Turn it down a little. A drone also lets go when the DAW stops or the
MIDI note ends.

**An LFO doesn't move anything.**
Check that its **To** knob isn't **None**, that **Amount** isn't 0, and that its chip in the drawer bar isn't
switched off (grey and struck through).

**My MIDI controller's knobs don't move CrunchBaby.**
Send the CCs on MIDI channel 1 (VST3 hosts only pass that channel on), and use the numbers in
[Knobs by MIDI CC](#knobs-by-midi-cc).

**A synced delay doesn't get longer at slow tempos.**
The delay holds times longer than 2.6 seconds to 2.6 seconds (for example **1 bar** below 92 BPM).

**The editor is too big or too small.**
Use the **WINDOW** buttons at the top right. The LFO drawer makes the window taller; close it with **LFOs**.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/crunchbaby/manual/>, with a PDF to
download.

For help with CrunchBaby, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

CrunchBaby is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it
means you accept the end user licence agreement that comes with it (`LICENSE` in the download).

CrunchBaby uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. CrunchBaby is an independent project, inspired by the Erica Synths Pērkons HD-01 drum
machine: it is not made, approved or supported by Erica Synths. It contains none of Erica Synths' code, while the
panel and layout are inspired by the original design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
