# Knots 1.2.1

*User manual · alittlesound studios*

![The Knots editor](images/Knots.png)

Knots is a digital oscillator voice with 48 sound models, from classic saws and sync sounds to vowels, FM, plucked
strings, drums, wavetables and noise. It is inspired by an open-source Eurorack oscillator module, and puts
everything on one panel: the oscillator, an attack/decay envelope, bit and sample-rate reduction, scales, and eight
LFOs that can run at audio rate. Play it from your keyboard or DAW, up to four notes at once.

## At a glance

- **Instrument** for macOS (VST3, Audio Unit, CLAP) and Windows (VST3, CLAP).
- **48 models** on a green segment display, each with two main controls, **TIMBRE** and **COLOR**, whose job
  changes with the model (the panel shows what they do).
- **Up to four voices**, with a choice of strike again or slur (legato) when you play one note at a time.
- **Attack/decay envelope** that can shape the level, and also push pitch, Timbre and Color.
- **Setup section**: bit depth, sample rate, pitch drift, the unit's own distortion ("signature"), octave, 49 scales
  with a root note, a fixed-pitch mode and analogue-style flattening.
- **Eight LFOs** in a drawer: five shapes, free, tempo-synced or audio-rate (optionally following the note you
  play), aimed at pitch, Timbre, Color, the model, the trigger, the decay, or at other LFOs.
- **Mod wheel and aftertouch** on each LFO's depth, and **MIDI learn** for every number knob.
- **Live modulation display**: a dot rides each modulated knob to show where the LFOs are pushing it.
- **Randomizers** for each section and for everything at once.

## Installing

Knots runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Knots-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Knots.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Knots.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Knots.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Knots doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Knots-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Knots.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Knots.clap` | `C:\Program Files\Common Files\CLAP` |

    `Knots.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Knots is an instrument: load it on an instrument (MIDI) track.

## Licence key and demo mode

Knots is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **ALITTLESOUND** name at the top left of the editor, and the sound goes quiet for 2 seconds
every 30 seconds, with short fades so it doesn't click.

### Entering your key

1. Buy Knots on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **ALITTLESOUND** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Knots checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Knots in your projects.

After that, Knots works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Knots to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Knots key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load Knots on an instrument track and play a few notes. You hear the first model, **Classic synth saw**
    (`CSAW` on the display).
2. Turn **TIMBRE** and **COLOR**, the two big knobs in the middle. The small grey text under each name tells you
    what they do for this model.
3. Click the green display. A grid of all 48 models opens: click one to choose it. Or turn the **MODEL** knob to
    step through them while you play.
4. Click **Envelope** under **LEVEL** to make each note a plucked attack/decay shape, then turn **DECAY** for longer
    or shorter notes. Turn **› TIMBRE** up to make the envelope open the sound at the start of each note.
5. Click **2**, **3** or **4** under **VOICES** to play chords.
6. Click **LFOs** at the bottom to open the drawer. In **LFO 1**, set **DESTINATION** to **Sound > Timbre**, then
    go back up and turn the small **MODULATION** knob next to **TIMBRE**: the LFO now sweeps the sound.
7. Stuck for ideas? Click **Randomize all** at the top right, or one of the dice buttons for a single section.

## The panel

The panel has a column on the left (**PLAY**, **HOLD**, **VOICES**), the oscillator across the top, the
**ENVELOPE** section bottom left, **SETUP** bottom right, and the LFO bar along the bottom.

### Knobs, in general

- **Drag up or down** to turn a knob.
- **Double-click** a knob to put it back to its default.
- Hold **Shift** while dragging for finer steps. The mouse wheel turns a knob too.
- **Right-click** a number knob for the MIDI learn menu (see [MIDI](#midi)).
- Hover over a control for a tooltip.
- Knobs that LFOs reach show small numbered **LFO** squares nearby, and, while sound is playing, a light dot on the
  knob's ring with a faint band showing how far the LFOs can push it (see [The LFOs](#the-lfos)).

### Top bar

| Control | What it does |
|---|---|
| **ALITTLESOUND** | Opens the licence panel (see [Licence key and demo mode](#licence-key-and-demo-mode)). |
| **Init all** | Puts every setting back to its default, LFOs included. Click once and it turns red and reads **Click to confirm**; click again within 3 seconds to do it. The window size, the drawer and your learned MIDI CCs stay. |
| **WINDOW 75% / 100% / 150% / 200%** | The size of the editor. 100% is the default. The size is saved with your project. |
| **Randomize all** | New random settings for the oscillator, envelope, setup, the depth knobs (**FM**, **MODULATION**, **COLOR MOD**, **MODEL MOD**) and all eight LFOs. See [Randomizers](#randomizers). |

### Left column: PLAY, HOLD and VOICES

| Control | Range | What it does |
|---|---|---|
| **PLAY** | button | Plays the last note you played (at velocity 100) for about 0.6 seconds. Handy to audition a sound without a keyboard. If LFOs are aimed at **Trigger**, their numbered squares show just under this button. |
| **HOLD** | on/off | Keeps notes sounding after you let go of the keys. Turned on while you hold notes, it latches them; turned on with nothing playing, it sounds the last note. With **LEVEL** on **Envelope**, a held voice drones at full level instead of dying away. Click again to let go. HOLD isn't saved with the project, so a project always opens silent. |
| **VOICES** (notes at once) | 1, 2, 3, 4 (default 1) | How many notes can play at the same time. With 1, Knots is monophonic and **NEW NOTE** chooses how notes join up. Changing this lets go of every note. Each voice is a little quieter when more are allowed, to leave headroom. |

### Oscillator: display and model

| Control | Range | What it does |
|---|---|---|
| The green display | click | Shows the model that's sounding, in four characters, with its full name underneath (for example **Classic synth saw**). Click it to open **CHOOSE A MODEL**: a grid of all 48 models, each tile showing its display code and name. The current one is outlined in orange. Click a tile to choose it and close the grid, or click **×** to close without changing. |
| **MODEL** (turn to browse) | 1 / 48 to 48 / 48 (default 1) | Steps through the models. The number underneath shows where you are in the list. |
| **MODEL MOD** (LFO depth) | −100 % to +100 % (default 0 %) | How far LFOs aimed at **Model** move it away from the chosen model. At 0 they do nothing. Negative values sweep the other way. See [The models](#the-models). |

When an LFO is aimed at **Model**, the display, the name and the Timbre/Color hints follow the model actually
sounding, up to 10 times a second.

### Oscillator: level and tuning

| Control | Range | What it does |
|---|---|---|
| **VELOCITY** (touch › level) | 0 % to 100 % (default 0 %) | How much note velocity changes the level. At 0 % every note plays at the same level, as on the module. At 100 % the level follows velocity fully. Velocity only changes the level, not the tone. |
| **VOLUME** (output) | Off (−60 dB) to +6.0 dB (default 0.0 dB) | Output level. Loud peaks are rounded off gently rather than clipped hard. |
| **FINE** (± 1 semitone) | −1.00 st to +1.00 st (default 0.00 st) | Fine tuning. |
| **COARSE** (± 4 octaves) | −48 st to +48 st (default 0 st) | Transposes in semitones. When an LFO is aimed at **FM (Pitch)**, this knob shows the live pitch movement. |

### Oscillator: TIMBRE, FM and COLOR

These are the heart of the sound. The grey text under **TIMBRE** and **COLOR** changes with the model to tell you
what each knob does (on the default model: "notch width" and "notch depth / polarity"). The full list is in
[The models](#the-models).

| Control | Range | What it does |
|---|---|---|
| **TIMBRE** | 0 % to 100 % (default 50 %) | The model's first sound control. |
| **MODULATION** (− ATT +) | −100 % to +100 % (default 0 %) | How much the LFOs aimed at **Timbre** move it. At +100 % an LFO at full Amount can sweep Timbre across its whole range; negative values turn the LFO upside down. At 0 the LFOs have no effect. |
| **FM** (pitch mod depth) | −100 % to +100 % (default 0 %) | How much the LFOs aimed at **FM (Pitch)** move the pitch. The knob is gentle near the middle and strong at the ends: at ±100 % an LFO at full Amount bends the pitch up to 30 semitones each way. Use small settings for vibrato and large ones, with an audio-rate LFO, for FM tones. |
| **COLOR** | 0 % to 100 % (default 50 %) | The model's second sound control. |
| **COLOR MOD** (− ATT +) | −100 % to +100 % (default 0 %) | How much the LFOs aimed at **Color** move it, as **MODULATION** does for Timbre. |
| Dice button (right of **COLOR MOD**) | button | Randomizes the model, **TIMBRE** and **COLOR**. |

### ENVELOPE

Each voice has its own attack/decay envelope. It starts each time a note strikes. The green display shows its shape
for the current **ATTACK** and **DECAY**.

| Control | Range | What it does |
|---|---|---|
| **ATTACK** (0 – 15) | 0 · 0.8 ms to 15 · 4.6 s (default 0 · 0.8 ms) | How long the envelope takes to rise. |
| **DECAY** (0 – 15) | 0 · 0.8 ms to 15 · 4.6 s (default 5 · 68 ms) | How long it takes to fall back. When LFOs are aimed at **Decay**, the readout shows the range they sweep (for example **5 – 12**). |
| **DELAY** (before strike) | None, 125 µs, 250 µs, 500 µs, 1 ms, 2 ms, 4 ms (default 125 µs) | A tiny wait between a note arriving and the oscillator being struck. You rarely need to change it; the longer settings make each strike start a few milliseconds late. |
| **› PITCH** (env amount) | 0 to 15 (default 0) | How far the envelope bends the pitch up at the start of each note. It's strong: each step is about 4 semitones, so 15 is five octaves. 1 to 3 gives drum-like pitch drops and zaps. |
| **› TIMBRE** (env amount) | 0 to 15 (default 0) | How far the envelope pushes **TIMBRE** up. At 15 it can open Timbre across almost its whole range. |
| **› COLOR** (env amount) | 0 to 15 (default 0) | The same for **COLOR**. |
| **LEVEL** | **Key gate** / **Envelope** (default Key gate) | **Key gate**: the sound plays at full level for as long as you hold the key (it opens in about 1 ms and closes in about 8 ms), and the envelope only shapes pitch, Timbre and Color. Struck and plucked models (Plucked string, Struck bell, Struck drum, Kick drum, Snare drum) ring out after you let go, as they do on the module. **Envelope**: the envelope shapes the level too, so every note is an attack/decay shape whatever its length. |
| **TRIGGER** | **Notes** / **Auto** (default Notes) | **Notes**: each new note strikes. **Auto**: the voice also strikes again whenever its pitch moves by half a semitone or more while it plays, for example from pitch bend, an LFO on pitch, a slurred note or a scale step. |
| **NEW NOTE** | **Strike again** / **Slur** (default Strike again) | Only with **VOICES** at 1. **Strike again**: every note restarts the sound and the envelope. **Slur**: a note played while another is still held (or while HOLD is on) only changes the pitch, for legato lines. |
| Dice button (top right of the section) | button | Randomizes attack, decay and the three envelope amounts. |

With one voice, Knots plays the most recent key you hold. Let go of it and the pitch goes back to the key you
are still holding, without a new strike.

### SETUP

Each of the first seven settings has a small green display showing its value as the module would, and a knob below
it. Turn the knob to change the setting.

| Control | Range | What it does |
|---|---|---|
| **BITS** (bit depth) | 2 bit, 3 bit, 4 bit, 6 bit, 8 bit, 12 bit, 16 bit (default 16 bit) | Reduces the bit depth for grit and crunch. 2 to 4 bit is very rough. |
| **RATE** (sample rate) | 4 kHz, 8 kHz, 16 kHz, 24 kHz, 32 kHz, 48 kHz, 96 kHz (default 96 kHz) | Reduces the sample rate, with the aliasing and metallic edge that brings. Knots runs internally at 96 kHz, so 96 kHz is clean. |
| **DRIFT** (wandering pitch) | Off, 1, 2, 3, Full (default Off) | Lets the pitch wander a little, like an unstable analogue oscillator. |
| **SIGNATURE** (own distortion) | Off, 1, 2, 3, Full (default Off) | Mixes in a fixed waveshaping distortion, a little "character" unique to this unit. |
| **OCTAVE** (transpose) | −2 to +2 octaves (default 0) | Transposes in octaves. |
| **SCALE** (notes snap to it) | Off, Semitones and 47 scales (default Off) | Snaps notes to a scale. The display shows a four-letter code; the full name is underneath the knob. See [Scales](#scales). |
| **ROOT** (of the scale) | C to B (default C) | The root note of the scale. |
| **RANGE** | **Normal** / **440 Hz** (default Normal) | **440 Hz**: every note plays the same pitch, A at 440 Hz (tooltip: "Every note plays A 440 Hz"). Good for drum models you want at one fixed pitch. **OCTAVE**, **FINE**, pitch bend, **DRIFT** and **› PITCH** still move it; **COARSE** and LFOs on **FM (Pitch)** don't. |
| **FLATTEN** | **Off** / **On** (default Off) | Makes the tuning go gradually flat as notes go higher, like an analogue oscillator that hasn't been calibrated for the top of its range. |
| Dice button (top right of the section) | button | Randomizes **BITS**, **RATE**, **DRIFT** and **SIGNATURE**. |

### The LFO bar

The bar along the bottom of the panel is always there, drawer open or closed.

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the drawer with the eight LFOs (the window grows taller). Whether it's open is saved with the project. |
| Destination names | For each destination that has LFOs aimed at it, a name (**Timbre**, **FM (Pitch)**, **LFO 3** ...) with the numbers of those LFOs. **Click a name to switch those LFOs off** (it turns grey and is crossed out); click again to switch them back on. Their settings stay, so this is a quick A/B. Then: "*n* of 8 LFOs in use". |
| **Randomize LFOs** | New random settings for all eight LFOs. |

## The models

The 48 models come from the module. Each one is struck when a note starts, and **TIMBRE** and **COLOR** move it in
its own way. The table shows each model in the order of the **MODEL** knob, with its display code, and what the two
knobs do (as printed on the panel). Some display codes use the module's little wave symbols instead of letters; these
are marked "symbols".

| # | Display | Model | Family | TIMBRE | COLOR |
|---|---|---|---|---|---|
| 1 | `CSAW` | Classic synth saw | Analogue-style | notch width | notch depth / polarity |
| 2 | symbols | Morphing waveform | Analogue-style | triangle to saw to pulse | tone / grit |
| 3 | symbols | Saw and square | Analogue-style | phase / pulse width | saw to square |
| 4 | `FOLD` | Wavefolder | Analogue-style | fold amount | sine to triangle |
| 5 | symbols | Buzz | Analogue-style | sine to comb | detune |
| 6 | `SUB` + symbol | Square with sub | Analogue-style | pulse width | sub level / octave |
| 7 | `SUB` + symbol | Saw with sub | Analogue-style | wave shape | sub level / octave |
| 8 | `SYN` + symbol | Square hard sync | Hard sync | sync interval | oscillator mix |
| 9 | `SYN` + symbol | Saw hard sync | Hard sync | sync interval | oscillator mix |
| 10 | symbols + `x3` | Triple saw | Three oscillators | osc 2 interval | osc 3 interval |
| 11 | symbols + `x3` | Triple square | Three oscillators | osc 2 interval | osc 3 interval |
| 12 | `/\x3` | Triple triangle | Three oscillators | osc 2 interval | osc 3 interval |
| 13 | `SIx3` | Triple sine | Three oscillators | osc 2 interval | osc 3 interval |
| 14 | `RING` | Triple ring mod | Three oscillators | osc 2 interval | osc 3 interval |
| 15 | symbols | Saw swarm | Detuned stacks | detune | high-pass |
| 16 | symbols | Saw comb | Detuned stacks | comb pitch | feedback |
| 17 | `TOY*` | Circuit-bent toy | Lo-fi | clock rate | bit glitches |
| 18 | `ZLPF` | Filter wave: low-pass | Filtered waves | cutoff | saw to square to tri |
| 19 | `ZPKF` | Filter wave: peak | Filtered waves | cutoff | saw to square to tri |
| 20 | `ZBPF` | Filter wave: band-pass | Filtered waves | cutoff | saw to square to tri |
| 21 | `ZHPF` | Filter wave: high-pass | Filtered waves | cutoff | saw to square to tri |
| 22 | `VOSM` | VOSIM formant | Voice and formant | formant 1 | formant 2 |
| 23 | `VOWL` | Vowel | Voice and formant | vowel a to u | formant shift |
| 24 | `VFOF` | Vowel FOF | Voice and formant | vowel a to u | formant shift |
| 25 | `HARM` | Harmonics | Additive | spectrum centre | spectrum shape |
| 26 | `FM` | FM | FM | FM amount | FM ratio |
| 27 | `FBFM` | Feedback FM | FM | FM amount | FM ratio |
| 28 | `WTFM` | Chaotic FM | FM | FM amount | FM ratio |
| 29 | `PLUK` | Plucked string | Physical model | damping | pluck position |
| 30 | `BOWD` | Bowed string | Physical model | bow friction | bow position |
| 31 | `BLOW` | Reed | Physical model | air pressure | geometry |
| 32 | `FLUT` | Flute | Physical model | air pressure | geometry |
| 33 | `BELL` | Struck bell | Percussion | damping | inharmonicity |
| 34 | `DRUM` | Struck drum | Percussion | damping | brightness |
| 35 | `KICK` | Kick drum | Percussion | decay | brightness |
| 36 | `CYMB` | Cymbal | Percussion | filter cutoff | tone to noise |
| 37 | `SNAR` | Snare drum | Percussion | tone | snappiness |
| 38 | `WTBL` | Wavetables | Wavetables | position | which table |
| 39 | `WMAP` | Wave map | Wavetables | map left to right | map down to up |
| 40 | `WLIN` | Wave line | Wavetables | position | smoothing |
| 41 | `WTx4` | Four-note waves | Wavetables | wave | chord |
| 42 | `NOIS` | Filtered noise | Noise | resonance | low to high-pass |
| 43 | `TWNQ` | Twin-peak noise | Noise | resonance | peak spacing |
| 44 | `CLKN` | Clocked noise | Noise | loop length | levels |
| 45 | `CLOU` | Granular cloud | Granular | density | pitch scatter |
| 46 | `PRTC` | Particle noise | Granular | density | pitch scatter |
| 47 | `QPSK` | Digital modem | Data | bit rate | data byte |
| 48 | `????` | Secret: Morse code | Hidden | Morse speed | static |

### What the families are good for

- **Analogue-style (1–7)**: the classic subtractive shapes. Classic synth saw and Saw with sub are instant basses
  and leads. Morphing waveform sweeps smoothly through the basic shapes with one knob. Wavefolder and Buzz get
  brighter and harsher as you turn **TIMBRE** up, which makes them great targets for **› TIMBRE**.
- **Hard sync (8–9)**: the tearing sync lead. Put an LFO or the envelope on **TIMBRE** to sweep the sync interval.
- **Three oscillators (10–14)**: **TIMBRE** and **COLOR** tune the second and third oscillators against the first,
  so one key plays a chord or a thick unison. Triple ring mod gives clangy, bell-like tones.
- **Detuned stacks (15–16)**: Saw swarm is a big supersaw-style pad, with **COLOR** thinning the bottom out. Saw
  comb adds a tuned comb for flanged, resonant tones.
- **Lo-fi (17)**: Circuit-bent toy is deliberately broken digital sound; pair it with low **BITS** and **RATE**.
- **Filtered waves (18–21)**: synth tones with a resonant filter character built in. **TIMBRE** is the cutoff, so
  **› TIMBRE** with a short decay gives filter plucks without a separate filter.
- **Voice and formant (22–24)**: talking, singing and choir-like tones. Sweep **TIMBRE** slowly with a sine LFO for
  vowel movement.
- **Additive (25)**: organ-like and glassy tones, from a cluster of harmonics you move with **TIMBRE**.
- **FM (26–28)**: bells, electric pianos, metallic basses. **COLOR** sets the ratio, **TIMBRE** the brightness;
  Chaotic FM gets noisy and unstable at high settings.
- **Physical models (29–32)**: Plucked string is struck by each note and rings on after you let go. Bowed string,
  Reed and Flute sustain while you hold the key.
- **Percussion (33–37)**: bells and a drum kit. Most of them ring out on their own after a short note. Try
  **RANGE** at **440 Hz** and set the pitch with **OCTAVE**, **FINE** or **COARSE** (in Normal range) to taste.
- **Wavetables (38–41)**: **TIMBRE** scans through the waves; an LFO on **TIMBRE** brings them to life. Four-note
  waves plays chords, chosen with **COLOR**.
- **Noise and granular (42–46)**: from tuned, resonant noise to clouds of grains. Useful for wind, risers,
  percussion and textures.
- **Digital modem (47)**: data-transmission bleeps and chirps.
- **Secret: Morse code (48)**: the module's hidden model. It's the last in the list and in the model grid (shown
  as `????`). Randomizers never pick it, and LFOs on **Model** don't move it or reach it.

### Sweeping through the models with an LFO

Aim an LFO at **Model** (**Sound > Model**) and turn **MODEL MOD** up or down. The sound then moves through the list
of models, around the one you chose. At **MODEL MOD** ±100 % and an LFO at full Amount, the sweep can reach every
model from 1 to 47. A slow sine or triangle travels through neighbouring models; **S&H** jumps between them at
random; an audio-rate LFO gives harsh, glitchy timbres. The display and the hints follow the model that's sounding.

## The LFOs

Click **LFOs** in the bar at the bottom to open the drawer. There are eight identical LFOs, **LFO 1** to **LFO 8**.
All of them are shared by every voice. Several LFOs can be aimed at the same destination: they add together.

### An LFO's controls

| Control | Range | What it does |
|---|---|---|
| Dice button (top right of the card) | button | Randomizes this LFO. |
| **DESTINATION** | see below (default None) | What the LFO moves. Click it for a menu: **None**, **Sound** (a submenu) and one submenu for each other LFO. |
| Shape buttons | Sine, Triangle, Square, Saw, S&H | The wave shape. Hover for its name. **S&H** (sample and hold) picks a new random level each cycle. While audio runs, a dot rides the chosen shape to show where the LFO is in its cycle (not in Audio mode, which is too fast to follow). |
| **FREE** / **SYNC** / **AUDIO** | (default FREE) | How the speed is set: see [Speed modes](#speed-modes). |
| **PITCH FOLLOW** | OFF / ON (default OFF) | Only appears in **AUDIO** mode. On, the LFO runs at a multiple of the note you played last (tooltip: "Pitch Follow: the LFO runs at a multiple of the note you play"). |
| Note under the mode buttons | | A reminder of how the destination works, for example "depth set by the FM knob" or "fires each time it rises". |
| **SPEED** / **DIVISION** / **RATIO** | 0 to 100 % of the knob (default middle) | The speed. The caption and readout change with the mode: Hz in FREE and AUDIO, a note length in SYNC, a multiple of the note with PITCH FOLLOW. |
| **AMOUNT** | 0 % to 100 % (default 50 %) | How much of the LFO reaches the destination. |
| **WHEEL** | 0 % to 100 % (default 0 %) | How much the mod wheel adds to **AMOUNT** (tooltip: "Mod wheel: adds up to this much to Amount"). |
| **TOUCH** | 0 % to 100 % (default 0 %) | How much aftertouch adds to **AMOUNT** (channel or polyphonic aftertouch, whichever is higher). |

**AMOUNT** plus what the wheel and aftertouch add can't go over 100 %. Set **AMOUNT** to 0 % and **WHEEL** up, and
the LFO only works when you push the mod wheel: classic vibrato on the wheel when it's aimed at **FM (Pitch)**.

### Destinations

| Destination | What it does | Depth set by |
|---|---|---|
| **None** | The LFO is unused. | |
| **Sound > FM (Pitch)** | Moves the pitch, up and down. | **FM** knob (nothing happens while it's at 0) |
| **Sound > Timbre** | Moves **TIMBRE**. | **MODULATION** knob |
| **Sound > Color** | Moves **COLOR**. | **COLOR MOD** knob |
| **Sound > Model** | Moves through the models around the one chosen. | **MODEL MOD** knob |
| **Sound > Trigger** | Strikes the voices each time the LFO rises above the middle, like a clock into the module's trigger input. It strikes the voices whose keys you hold; with no key held, it plays the last note again. In **Key gate** level, the sound is also on only while the LFO is above the middle, so a square wave chops the sound rhythmically. | **AMOUNT** only |
| **Sound > Decay** | Sweeps the envelope's decay longer, from the **DECAY** knob's setting upward (from the bottom of the wave to the top). At **AMOUNT** 100 % it adds up to 15 steps (it can't go past 15). | **AMOUNT** only |
| **LFO *n* > Amount** | Moves another LFO's **AMOUNT**. At full Amount it moves that knob up to half its range each way. | **AMOUNT** |
| **LFO *n* > Speed** | Moves another LFO's speed in the same way. It has no effect while that LFO is in **SYNC** mode. | **AMOUNT** |

An LFO can't be aimed at itself, but LFOs can modulate each other in a loop: LFO 1 on LFO 2's Speed and LFO 2 on LFO
1's Amount works fine and gives slowly evolving, unpredictable movement.

### Speed modes

| Mode | Speed range | Notes |
|---|---|---|
| **FREE** | 0.02 Hz to 30 Hz (default 0.77 Hz) | Runs on its own, from one cycle in 50 seconds to fast wobbles. |
| **SYNC** | 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T, 1/32 (default 1/4) | Locked to your DAW's tempo. While the transport runs it's locked to the song position too, so it lands in the same place every time you play the song. "." is dotted, "T" is a triplet. |
| **AUDIO** | 20 Hz to 1000 Hz (default about 141 Hz) | Audio-rate modulation: aimed at **FM (Pitch)**, **Timbre** or **Color** it adds new overtones, sidebands and growl rather than movement. |
| **AUDIO** with **PITCH FOLLOW** | × 0.125, × 0.25, × 0.5, × 0.75, × 1, × 1.25, × 1.5, × 2, × 2.5, × 3, × 4, × 5, × 6, × 8 (default × 2.00) | The LFO runs at that multiple of the note you played last, so FM tones stay in tune across the keyboard. Whole-number ratios sound harmonic; × 1.25, × 2.5 and the like sound more bell-like. |

LFOs are updated 4,000 times a second, as the module reads its inputs, so audio-rate modulation has a slightly gritty,
stepped character, especially at the top of the range.

### Seeing what the LFOs do

- **Numbered squares** next to a knob show which LFOs are aimed at it: under **PLAY** (Trigger), under **MODEL MOD**
  (Model), under the **TIMBRE** and **COLOR** names, under **FM**, and under **DECAY**.
  - **Filled**: the LFO is reaching the knob.
  - **Outlined**: the depth knob for that destination is at 0, so the LFO has no effect yet (tooltip: "Outlined: the
    depth knob is at 0, so they have no effect yet").
  - **Grey**: those LFOs are switched off in the LFO bar.
- **Live modulation**: while sound is playing, the **MODEL**, **TIMBRE**, **COLOR**, **COARSE** (for FM) and
  **DECAY** knobs, and the LFOs' own **SPEED** and **AMOUNT** knobs when something moves them, show a light dot on
  their ring where they're being pushed right now, over a faint band showing how far they can go.
- **The LFO bar** lists every destination in use with its LFO numbers. Click a name to switch those LFOs off or on.

## Scales

With **SCALE** on, every note (and **COARSE**) snaps to the nearest note of the scale, built on **ROOT**. **FINE**,
pitch bend, **DRIFT**, LFOs on **FM (Pitch)** and **› PITCH** act after the scale, so they aren't snapped.

The scales, in knob order (display code in brackets):

- **Off** (`OFF`), **Semitones** (`SEMI`)
- Church modes: **Ionian (major)** (`IONI`), **Dorian** (`DORI`), **Phrygian** (`PHRY`), **Lydian** (`LYDI`),
  **Mixolydian** (`MIXO`), **Aeolian (minor)** (`AEOL`), **Locrian** (`LOCR`)
- **Blues major** (`BLU+`), **Blues minor** (`BLU-`), **Pentatonic major** (`PEN+`), **Pentatonic minor** (`PEN-`),
  **Folk** (`FOLK`), **Japanese** (`JAPA`), **Gamelan** (`GAME`), **Gypsy** (`GYPS`), **Arabian** (`ARAB`),
  **Flamenco** (`FLAM`), **Whole tone** (`WHOL`)
- Other tunings: **Pythagorean** (`PYTH`), **Quarter tone Eb** (`EB/4`), **Quarter tone E** (`E /4`),
  **Quarter tone Ea** (`EA/4`)
- Indian ragas: **Bhairav**, **Gunakri**, **Marwa**, **Shree**, **Purvi**, **Bilawal**, **Yaman**, **Kafi**,
  **Bhimpalasree**, **Darbari**, **Rageshree**, **Khamaj**, **Mimal**, **Parameshwari**, **Rangeshwari**,
  **Gangeshwari**, **Kameshwari**, **Pa Kafi**, **Natbhairav**, **Malkauns**, **Bairagi**, **B Todi**,
  **Chandradeep**, **Kaushik Todi**, **Jogeshwari**

The Pythagorean, quarter-tone and raga scales include notes between the usual semitones.

## Randomizers

Each dice button gives new random settings for its part of the panel. Your DAW's undo usually takes them back, or
save a copy of the project first.

| Button | What it changes |
|---|---|
| Dice by **COLOR MOD** | The model (any but the secret one), **TIMBRE** and **COLOR**. |
| Dice in **ENVELOPE** | **ATTACK** (0 to 9), **DECAY** (3 to 15), and the envelope amounts. **› PITCH** stays at 0 most of the time, and is small (1 to 3) when it isn't; **› TIMBRE** and **› COLOR** are sometimes left at 0. |
| Dice in **SETUP** | **BITS** (4 bit to 16 bit), **RATE** (8 kHz to 96 kHz), **DRIFT** and **SIGNATURE**. |
| Dice on an LFO card | That LFO: a sound destination, a shape, a mode (mostly FREE or SYNC, AUDIO about one time in six, sometimes with PITCH FOLLOW), a speed and an **AMOUNT** of at least 10 %. |
| **Randomize LFOs** | All eight LFOs, as above. |
| **Randomize all** | All of the above, plus the depth knobs so the LFOs are heard: **FM** gently (up to ±30 %), **MODULATION**, **COLOR MOD** and **MODEL MOD** up to ±70 %. |

The randomizers don't change **VOICES**, **VOLUME**, **VELOCITY**, tuning, **LEVEL**, **TRIGGER**, **NEW NOTE**,
**OCTAVE**, **SCALE**, **ROOT**, **RANGE** or **FLATTEN**.

## Saving sounds

Knots has no built-in preset browser. Everything is saved with your project: every setting, the window size,
whether the LFO drawer is open, and your MIDI-learned CCs. **PLAY** and **HOLD** aren't saved, so a project opens
silent. To keep a sound for other projects, use your DAW's own way of saving plug-in presets.

## Using Knots in your DAW

Knots is an instrument with a stereo output (the same sound on both sides). Put effects after it as you like.

### Logic Pro

Create a **Software Instrument** track, click the instrument slot and choose **AU Instruments > alittlesound >
Knots**.

### Ableton Live

In the browser, open **Plug-ins** (turn on **Use VST3 Plug-in System Folders** in Live's **Plug-ins** settings if
you don't see it), find **Knots** and drag it onto a MIDI track.

### Bitwig, Reaper and others

Add Knots as an instrument on an instrument or MIDI track, in VST3 or CLAP form.

### Automation

Every control can be automated. A few have different names in your DAW's automation list:

| On the panel | In the automation list |
|---|---|
| **MODULATION** | Timbre Atten |
| **COLOR MOD** | Color Atten |
| **MODEL MOD** | Model Atten |
| **FM** | FM Atten |
| **DELAY** | Trigger Delay |
| **› PITCH**, **› TIMBRE**, **› COLOR** | Env to Pitch, Env to Timbre, Env to Color |
| An LFO's **DESTINATION**, shape, mode, **PITCH FOLLOW**, speed, **AMOUNT**, **WHEEL**, **TOUCH** | LFO *n* Destination, Shape, Mode, Pitch Follow, Speed, Amount, Wheel, Touch |
| The on/off switches in the LFO bar | LFOs to FM (Pitch), LFOs to Timbre ... LFOs to LFO *n* |

## MIDI

### Notes

- Knots plays MIDI notes on any channel.
- **Velocity** sets the level as much as the **VELOCITY** knob allows (none at 0 %, the default).
- **Pitch bend** bends ±2 semitones.
- **Sustain pedal** (CC 64) holds notes after you let go of the keys, as usual.
- With **VOICES** at 2 to 4, each new note takes a free voice first, then the one released longest ago; if every
  voice is held, the oldest note is taken over. Playing a note that's still held (by a key, the pedal or HOLD)
  restarts it on the same voice.
- With **VOICES** at 1, the most recent key you hold plays; see **NEW NOTE** for strike or slur.
- A very short note still sounds for at least 5 milliseconds.

### Controllers

| Message | What it does |
|---|---|
| Mod wheel (CC 1) | Adds to the **AMOUNT** of each LFO, as much as its **WHEEL** knob says. |
| Aftertouch (channel or polyphonic) | Adds to the **AMOUNT** of each LFO, as much as its **TOUCH** knob says. With polyphonic aftertouch, the key pressed hardest counts. |
| Sustain (CC 64) | Sustain pedal. |
| Reset All Controllers (CC 121) | Puts the mod wheel and aftertouch back to 0. |
| All Notes Off (CC 123) | Lets go of every note. |
| All Sound Off (CC 120) | Lets go of every note, resets the mod wheel and aftertouch, stops every voice at once and turns **HOLD** off. |

### MIDI learn

You can control any number knob with a MIDI CC: **TIMBRE**, **COLOR**, **MODULATION**, **COLOR MOD**, **MODEL
MOD**, **FM**, **COARSE**, **FINE**, **VELOCITY**, **VOLUME**, the three envelope amounts, and each LFO's speed,
**AMOUNT**, **WHEEL** and **TOUCH**. (The knobs that choose from a list, such as **MODEL**, **ATTACK**, **DECAY**,
**DELAY** and the **SETUP** knobs, can't be learned.)

1. Right-click the knob and choose **Learn MIDI CC**. A red ring pulses around it while it waits.
2. Move a knob or fader on your controller (or send a CC from a MIDI effect or your DAW). The knob now follows that
    CC, from fully left at 0 to fully right at 127.

Hover over a learned knob to see its CC ("MIDI CC 20 (right-click to change)"). The right-click menu then offers:

- **Learn another MIDI CC**: replaces its CC with a new one.
- **Cancel MIDI learn**: while it's waiting.
- **Forget MIDI CC *n***: this knob only.
- **Forget all MIDI CCs**: every knob.

Each CC moves one knob, and each knob has one CC: learning a CC that's already in use moves it to the new knob.
Learned CCs are saved with your project (**Init all** doesn't clear them). These CCs can't be learned because they
have other jobs: 0 and 32 (bank select), 1 (mod wheel), 6 and 38 (data entry), 64 (sustain), 96 to 101 (RPN/NRPN)
and 120 to 127 (channel mode messages).

## Tips

- **Drum machine in one plug-in**: choose Kick drum, Snare drum or Cymbal, set **RANGE** to **440 Hz**, and tune
  with **OCTAVE** and **FINE**. Add a little **› PITCH** (1 or 2) for punch.
- **Self-playing pulse**: aim an LFO at **Trigger**, set it to **SYNC** at 1/16, turn **HOLD** on and let it run.
  Add a second LFO on **Timbre** or **Model** to make every hit different.
- **Random bleeps from one key**: set **TRIGGER** to **Auto**, aim an **S&H** LFO at **FM (Pitch)** and turn **FM**
  up. Each random jump in pitch strikes the sound again, so one held key plays a stream of new notes.
- **Plucks without a filter**: **LEVEL** on **Envelope**, a short **DECAY**, **› TIMBRE** around 8 on a filter
  wave or wavefolder model.
- **FM that stays in tune**: an LFO in **AUDIO** with **PITCH FOLLOW** at × 1 or × 2 on **Timbre** or **FM (Pitch)**.
- **Expressive wheel**: set an LFO's **AMOUNT** to 0 and **WHEEL** to 100 %, aimed at **Model**, with **MODEL MOD**
  low. The mod wheel then wobbles between neighbouring models.
- **Lo-fi**: **BITS** at 6 or 8 bit with **RATE** at 16 kHz, a touch of **DRIFT** and **SIGNATURE**.
- **Compare with and without LFOs**: click a destination name in the LFO bar to switch its LFOs off and on.

## Troubleshooting

**I hear nothing.**
Check **VOLUME** isn't at **Off**. With **LEVEL** on **Envelope** and a very short **DECAY**, notes can be too short
to hear: turn **DECAY** up. In demo mode the sound also drops out for 2 seconds every 30 seconds.

**An LFO does nothing.**
Look at its numbered square next to the knob. If it's outlined, the depth knob (**FM**, **MODULATION**,
**COLOR MOD** or **MODEL MOD**) is at 0: turn it up. If it's grey, its destination is switched off in the LFO bar:
click the name there. An LFO on another LFO's speed does nothing while that LFO is in **SYNC**.

**Every note plays the same pitch.**
**RANGE** is on **440 Hz**. Click **Normal**.

**Notes are out of tune or jump to other notes.**
Check **SCALE** (Off for normal tuning), **FLATTEN**, **DRIFT**, **OCTAVE**, **COARSE** and **FINE**.

**Notes keep ringing after I let go.**
**HOLD** is on, the sustain pedal is down, or the model is a struck or plucked one (these ring out in **Key gate**
level by design). Choose **Envelope** level to control how long they last with **DECAY**.

**Only one note plays at a time.**
Set **VOICES** to 2, 3 or 4.

**The display changes on its own.**
An LFO is aimed at **Model**, and the display shows the model actually playing.

**HOLD switched itself off.**
Knots received All Sound Off (CC 120), which some DAWs send when you stop or press their panic button.

**A learned knob doesn't respond.**
Check the CC isn't one of the reserved ones listed under [MIDI learn](#midi-learn). In VST3 hosts, if a controller
doesn't respond, try sending it on MIDI channel 1.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/knots/manual/>, with a PDF to
download.

For help with Knots, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Knots is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Knots uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Knots is an independent project, inspired by an open-source Eurorack oscillator module;
it is not made, approved or supported by the module's makers, and its panel is its own design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
