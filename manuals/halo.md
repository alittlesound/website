# Halo 1.2.2

*User manual · alittlesound studios*

![The Halo editor](images/Halo.png)

Halo is a resonator instrument. Every MIDI note you play strikes a resonating body: a set of tuned partials, a
string with strings ringing along in sympathy, a stiff metallic string, a small FM voice, strummed chords or a string
in a reverb. It is inspired by an open-source Eurorack resonator module. Use it for bells, plucks, mallets, glassy
pads and drones that move, with eight LFOs that can modulate the sound, and each other, from slow drifts to audio rate.

## At a glance

- **Instrument**: VST3, Audio Unit and CLAP on the Mac; VST3 and CLAP on Windows.
- Six resonator models: **Modal**, **Sympathetic Strings**, **Inharmonic String**, **FM Voice**, **Quantized
  Chords** and **String + Reverb**.
- One, two or four voices: notes ring on into each other.
- Every note is a strike: the sound rings for as long as **DAMPING** lets it, whatever you do with the key.
- Eight LFOs (sine, triangle, square, saw, sample and hold) in a drawer under the panel, free-running, synced to
  your DAW's tempo, or at audio rate, with Pitch Follow.
- LFOs can modulate other LFOs' Amount and Speed. The mod wheel and aftertouch can raise any LFO's Amount.
- Live modulation display on every knob an LFO moves.
- MIDI learn on every knob, dice buttons for quick new sounds, four window sizes.

## Installing

Halo runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Halo-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Halo.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Halo.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Halo.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Halo doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Halo-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Halo.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Halo.clap` | `C:\Program Files\Common Files\CLAP` |

    `Halo.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Halo is an instrument: load it on an instrument (MIDI) track.

## Licence key and demo mode

Halo is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **ALITTLESOUND** name at the top left of the editor, and the sound goes quiet for 2 seconds
every 30 seconds, with short fades so it doesn't click.

### Entering your key

1. Buy Halo on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **ALITTLESOUND** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Halo checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Halo in your projects.

After that, Halo works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Halo to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Halo key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load Halo on an instrument track and play a note. You hear the default patch: the **Modal** model, a short
    bell-like strike. Halo is silent until the first note.
2. Turn **DAMPING** up for a longer ring, down for a dull knock. Turn **BRIGHTNESS** up for a harder, more glassy
    hit.
3. Sweep **STRUCTURE** while notes ring: the body changes from woody and tubular, through string-like, to plates
    and bells.
4. Click the other models on the right (**Sympathetic Strings**, **Quantized Chords**, **String + Reverb** …) and
    play again. Each one gives the knobs a different job (see [The resonator models](#the-resonator-models)).
5. Choose **2** or **4** under **VOICES** and play a chord or quick notes: earlier notes keep ringing.
6. Click **LFOs** at the bottom left to open the LFO drawer. On **LFO 1**, choose **Destination > Sound >
    Brightness**. Nothing changes yet: turn the **ATTEN** knob next to **BRIGHTNESS** to the right. Now the LFO moves
    Brightness, and you see the light dot riding the knob's ring.
7. Not sure where to start? Click **Randomize all** at the top right, then shape the result.

## The panel

The panel has a top bar, three sections (tone on the left, exciter and level in the middle, model and voices on the
right) and the LFO drawer underneath.

### Using the knobs

- **Drag** a knob up or down to turn it.
- **Double-click** a knob to put it back to its default.
- Hold **Shift** while dragging for finer steps. The mouse wheel turns a knob too.
- **Right-click** a knob for MIDI learn (see [MIDI learn](#midi-learn)).
- The value is shown in teal next to or under each knob (the small **ATTEN** knobs show no value).

### Top bar

| Control | What it does |
|---|---|
| **ALITTLESOUND** | Opens the licence panel (see [Licence key and demo mode](#licence-key-and-demo-mode)). **DEMO** shows next to it until a key is entered. |
| **WINDOW 75% / 100% / 150% / 200%** | The size of the editor window. 100% is the default. The size is saved with your project. |
| **Randomize all** (dice) | New random settings for the tone, the exciter, the model, the attenuverters and all eight LFOs (see [Randomizing](#randomizing)). |

### Left section: the tone

Four big knobs, each with its own attenuverter (**– ATTEN +**) to the right. The small squares under a knob's value
show which LFOs are aimed at it (see [Seeing the modulation](#seeing-the-modulation)).

| Control | Range | Default | What it does |
|---|---|---|---|
| **FREQUENCY** | -30 to +30 st | 0 st | Transposes Halo in semitones. At 0 st a note plays at its own pitch. |
| **STRUCTURE** | 0 to 100 % | 25 % | The shape of the resonating body: its harmonic make-up, the tuning of the sympathetic strings, the FM ratio or the chord, depending on the model. |
| **BRIGHTNESS** | 0 to 100 % | 60 % | How bright the strike and the high partials are. Low is soft and woody, high is hard and glassy. |
| **DAMPING** | 0 to 100 % | 60 % | How long the sound rings. Low is a short knock, high rings for a long time. |
| **– ATTEN +** (one per knob) | -100 to +100 % | 0 % | How much the LFOs aimed at that knob move it. At 0 they have no effect. To the right they move it the way the LFO goes; to the left, upside down. |

The tone dice button at the top right of this section randomizes **STRUCTURE**, **BRIGHTNESS** and **DAMPING**.

### Middle section: the exciter and level

| Control | Range | Default | What it does |
|---|---|---|---|
| **POSITION** | 0 to 100 % | 25 % | Where the body is struck or plucked, which changes which partials sound. In **FM Voice** it is the feedback amount; in **String + Reverb** it also sets the stereo spread. |
| **– ATTEN +** (under Position) | -100 to +100 % | 0 % | How much the LFOs aimed at **POSITION** move it. |
| **FINE TUNE** | -100 to +100 ct | 0 ct | Fine tuning in cents, up to a semitone each way. |
| **VELOCITY** | 0 to 100 % | 50 % | How much key velocity changes how hard the body is struck. At 0 % every note is struck equally hard; at 100 % soft notes are much quieter than hard ones. |
| **STRIKE LEVEL** | 0 to 200 % | 100 % | How hard every note strikes the body, from silent at 0 % to twice the normal strike at 200 %. |
| **VOLUME** | Off (-60 dB) to +6 dB | 0.0 dB | The output level. Turned fully left it reads **Off**. |

The exciter dice button at the top right of this section randomizes **POSITION**, **STRIKE LEVEL** and
**VELOCITY**.

### Right section: model and voices

| Control | Choices | Default | What it does |
|---|---|---|---|
| **RESONATOR · MODEL** | Modal, Sympathetic Strings, Inharmonic String, FM Voice, Quantized Chords, String + Reverb | Modal | The kind of resonating body. See [The resonator models](#the-resonator-models). |
| **VOICES** | 1, 2, 4 | 1 | How many notes can ring at the same time. See [Voices and playing](#voices-and-playing). |

### The LFO bar and drawer

The bar along the bottom is always there:

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the LFO drawer. The window grows to make room. Whether the drawer is open is saved with your project. |
| The names in the bar | One name for each knob (or LFO) that has LFOs aimed at it, with the numbers of those LFOs. Click a name to switch those LFOs off; click again to switch them back on. Their settings stay, so you can compare the sound with and without them. A switched-off name is grey and crossed through. |
| **… of 8 LFOs in use** | How many LFOs are aimed somewhere. |
| **Randomize LFOs** (dice) | New random settings for all eight LFOs. |

The drawer holds eight LFO cards, described in [The LFOs](#the-lfos).

## The resonator models

All six models are played the same way: each note strikes the body at the note's pitch. What **STRUCTURE**,
**BRIGHTNESS**, **DAMPING** and **POSITION** do changes a little from model to model.

### Modal

A modal resonator: a set of tuned partials, like a struck bar, plate, tube or bell.

- **STRUCTURE** changes how the partials are spread. Around 25 % (the default) they line up like a string's
  harmonics. Turned left they bunch closer together, for dull, woody and tubular tones; turned right they spread out
  into the clangorous, inharmonic sound of plates and bells.
- **BRIGHTNESS** sets how many high partials ring.
- **DAMPING** sets the decay.
- **POSITION** is where the body is struck: moving it changes which partials are loud, a bit like moving a
  microphone along a bar.

With one voice, the left and right outputs carry different sets of partials, which gives a wide stereo image.

### Sympathetic Strings

A plucked string with several more strings that ring along with it in sympathy, like a sitar or the drone strings
of some folk instruments.

- **STRUCTURE** sets the tuning of the sympathetic strings, gliding through intervals such as octaves and fifths.
- **BRIGHTNESS**, **DAMPING** and **POSITION** shape the main string; the sympathetic strings follow.

### Inharmonic String

A single string with adjustable stiffness.

- **STRUCTURE** at 25 % (the default) gives a clean, harmonic string. Turned away from 25 % in either direction the
  string becomes stiffer and more inharmonic: metallic, piano-wire and bell-like tones.
- **POSITION** is the pluck position.

### FM Voice

A small two-operator FM voice, struck like the others.

- **STRUCTURE** is the frequency ratio between the two operators: it changes the basic tone, from mellow to
  metallic.
- **BRIGHTNESS** is the amount of FM: more is brighter and harsher.
- **DAMPING** sets the decay.
- **POSITION** is the feedback amount, for a rougher, noisier edge.

### Quantized Chords

Like **Sympathetic Strings**, but the strings are tuned to a chord on the note you play. **STRUCTURE** chooses the
chord from eleven, in steps:

| Voices | Chords, from **STRUCTURE** left to right |
|---|---|
| 1 or 2 | octave, fifth, sus4, minor, minor 7th, minor 9th, minor 11th, 6/9, major 9th, major 7th, major |
| 4 | the note with one more interval: octave below, 2nd, minor 3rd, major 3rd, 4th, 5th, 6th, minor 7th, major 7th, octave above, octaves above and below |

With four voices each voice has fewer strings, so the "chords" become two-note intervals.

### String + Reverb

A string sent through a built-in reverb.

- **DAMPING** sets the string's decay and also the size and amount of the reverb.
- **BRIGHTNESS** sets the brightness of the string and the reverb.
- **POSITION** sets the stereo spread.

## Voices and playing

- **Every note is a strike.** Halo doesn't hold notes: releasing the key does nothing, and the sound rings for as
  long as **DAMPING** lets it. There is no sustain pedal for the same reason.
- **VOICES 1**: each new note retunes the one resonator and strikes it again.
- **VOICES 2** or **4**: each new note goes to the next resonator in turn, so earlier notes keep ringing. With more
  voices each resonator has a little less detail (fewer partials or fewer sympathetic strings), so one voice is the
  richest. The voices are spread between the left and right outputs.
- Changing **VOICES** restarts the resonators, so the sound stops for a moment.
- **Chords:** notes that arrive together are struck 5 ms apart, each on its own voice, so chords sound together
  but every note gets its own strike.
- **Velocity** sets how hard each note strikes, as much as the **VELOCITY** knob allows.
- **Pitch bend** bends all ringing notes, up to 2 semitones each way.

## The LFOs

Click **LFOs** in the bar to open the drawer. There are eight LFOs, each on its own card. An LFO does nothing until
you give it a destination.

### An LFO card

| Control | Range | Default | What it does |
|---|---|---|---|
| **LFO 1** … **LFO 8** dice | | | Randomizes this LFO. |
| **DESTINATION** | None, Sound, LFO 1-8 | None | What the LFO moves. **Sound** opens a list of **Frequency**, **Structure**, **Brightness**, **Damping** and **Position**. **LFO 1** … **LFO 8** (every LFO but this one) each open **Amount** and **Speed**, to modulate that LFO. |
| Shape buttons | Sine, Triangle, Square, Saw, S&H | Sine | The wave. Hold the mouse over a button to see its name. **S&H** (sample and hold) jumps to a new random value every cycle. |
| **FREE / SYNC / AUDIO** | | FREE | How the speed is set (below). |
| **PITCH FOLLOW** | Off, On | Off | Only shown in **AUDIO** mode. On, the LFO runs at a multiple of the note you play. |
| **SPEED** / **DIVISION** / **RATIO** | see below | 0.77 Hz | How fast the LFO runs. The label changes with the mode. |
| **AMOUNT** | 0 to 100 % | 50 % | How strongly the LFO moves its destination. |
| **WHEEL** | 0 to 100 % | 0 % | How much the mod wheel adds to **AMOUNT**. |
| **TOUCH** | 0 to 100 % | 0 % | How much aftertouch adds to **AMOUNT**. |

### Speed in each mode

| Mode | Knob label | Range |
|---|---|---|
| **FREE** | **SPEED** | 0.02 Hz (one cycle every 50 seconds) to 30 Hz |
| **SYNC** | **DIVISION** | 8 bars, 4 bars, 2 bars, 1 bar, 1/2., 1/2, 1/4., 1/2T, 1/4, 1/8., 1/4T, 1/8, 1/16., 1/8T, 1/16, 1/16T, 1/32 (the default is 1/4) |
| **AUDIO** | **SPEED** | 20 Hz to 1000 Hz |
| **AUDIO** with **PITCH FOLLOW** on | **RATIO** | × 0.125, × 0.25, × 0.5, × 0.75, × 1, × 1.25, × 1.5, × 2, × 2.5, × 3, × 4, × 5, × 6, × 8 the pitch of the latest note (the default is × 2) |

- In **SYNC** mode the LFO follows your DAW's tempo. While the transport runs it is locked to the song position, so
  it lines up with the bars every time you play the song. While the transport is stopped it runs freely at the
  tempo.
- **AUDIO** mode is fast enough to be heard as a tone of its own: on **Frequency** it gives FM-like sidebands, on
  other destinations a buzzing, ring-modulated texture. With **PITCH FOLLOW** the effect keeps the same character
  on every note.

### How an LFO reaches a knob

An LFO reaches a sound knob **through that knob's attenuverter** (**– ATTEN +**). So two settings decide how far the knob moves: the LFO's **AMOUNT** and the knob's **ATTEN**.

- With **ATTEN** at 0, LFOs aimed at that knob do nothing. Their squares next to the knob are outlined, not filled,
  as a reminder.
- **ATTEN** has a gentle curve around the centre, for fine control of small amounts:

  | ATTEN | Structure, Brightness, Damping, Position: how far an LFO at **AMOUNT** 100 % moves the knob, each way | Frequency: how far, each way |
  |---|---|---|
  | 25 % | about 6 % | about 0.2 semitones |
  | 50 % | 25 % | 3 semitones |
  | 75 % | about 56 % | about 15 semitones |
  | 100 % | 100 % | 48 semitones (4 octaves) |

- Turning **ATTEN** to the left gives the same amounts with the LFO upside down.
- **LFOs add up.** Several LFOs aimed at the same knob are added together, so you can combine a slow drift with a
  fast wobble. The knob can't go past the ends of its travel.

### LFOs that modulate LFOs

Choose **DESTINATION > LFO n > Amount** or **Speed** to have one LFO modulate another.

- At **AMOUNT** 100 % the modulating LFO moves the other LFO's **AMOUNT** or **SPEED** knob by up to half its travel
  each way.
- No attenuverter is needed: the modulating LFO's own **AMOUNT** sets the depth.
- A synced LFO's speed can't be modulated: it stays locked to the song. Squares for such an LFO are drawn outlined.
- LFOs can modulate each other in a loop (LFO 1 moves LFO 2, LFO 2 moves LFO 1). That is fine, and good for
  unpredictable, organic movement.
- The names in the LFO bar include **LFO 1** … **LFO 8** when other LFOs are aimed at them, and clicking one switches
  those LFOs off and on, like the knobs' names.

### Mod wheel and aftertouch

Each LFO's **WHEEL** and **TOUCH** knobs set how much the mod wheel and aftertouch add to its **AMOUNT**. With the
wheel fully up, **WHEEL** at 40 % adds 40 % to **AMOUNT** (never past 100 %).

Set **AMOUNT** to 0 % and **WHEEL** up, and the LFO only works when you push the wheel: classic vibrato on the
wheel. Aftertouch is the higher of channel pressure and polyphonic pressure.

### Seeing the modulation

- **Squares next to a knob:** **LFO** and one small numbered square for each LFO aimed at it. Filled: the LFO is
  moving the knob. Outlined: the knob's **ATTEN** is at 0, so the LFO has no effect yet. Grey: those LFOs are switched
  off in the LFO bar. Hold the mouse over them for a reminder.
- **The live dot and band:** while audio runs, a light dot rides the ring of each knob an LFO is moving, showing
  where the LFOs are pushing it right now, over a faint band that shows how far they can reach. The LFOs' **AMOUNT**
  and **SPEED** knobs show the same when other LFOs, the mod wheel or aftertouch move them.
- **The dot on the shape:** on each LFO card a dot rides the chosen wave, showing where the LFO is in its cycle. It
  isn't shown in **AUDIO** mode, which is too fast to follow.

## Randomizing

Every dice button gives new random settings at once. Your DAW sees each change, as if you had turned the knobs.

| Button | What it changes |
|---|---|
| **Randomize all** (top bar) | **STRUCTURE**, **BRIGHTNESS**, **DAMPING**, **POSITION**, **STRIKE LEVEL**, **VELOCITY**, the model, all eight LFOs and the five attenuverters (Frequency's gently, within ±30 %; the others within ±70 %). It leaves **FREQUENCY**, **FINE TUNE**, **VOLUME**, **VOICES** and the LFOs' **WHEEL** and **TOUCH** alone. |
| Tone dice (left section) | **STRUCTURE**, **BRIGHTNESS**, **DAMPING**. |
| Exciter dice (middle section) | **POSITION**, **STRIKE LEVEL** (40 to 160 %), **VELOCITY**. |
| **Randomize LFOs** (LFO bar) | All eight LFOs. |
| Dice on an LFO card | That LFO. |

A randomized LFO gets one of the five sound destinations, a random shape and speed, and an **AMOUNT** between 10 and
100 %. It is mostly **FREE** or **SYNC**; about one time in six it is **AUDIO**, half of those with **PITCH
FOLLOW**. Remember that an LFO only moves a knob once that knob's **ATTEN** is turned away from 0: **Randomize
LFOs** alone may seem to do nothing if all the attenuverters are at 0. **Randomize all** sets them for you.

## Saving sounds

Halo has no preset browser of its own. Everything is saved with your project: every knob and button, the LFOs, the
LFO bar's on/off switches, the MIDI CCs you have learned, the window size and whether the drawer is open. To keep a
sound for other projects, use your DAW's own way of saving plug-in presets (for example the **Save As…** item in
Logic's plug-in header, or saving a preset or rack in Ableton Live).

All of Halo's settings can be automated in your DAW, including the LFOs' settings and the bar's on/off switches
(named "LFOs to Brightness", "LFOs to LFO 3" and so on).

## Using Halo in your DAW

Halo is an instrument with a stereo output. It has no audio input.

- **Logic Pro:** create a **Software Instrument** track and choose **AU Instruments > alittlesound > Halo** in the
  instrument slot.
- **Ableton Live:** drag Halo from **Plug-ins** in the browser onto a MIDI track (or double-click it with a MIDI track
  selected).
- **Bitwig Studio, Reaper and others:** add Halo to an instrument track as you would any other instrument (VST3 or
  CLAP).

The **SYNC** LFOs follow your DAW's tempo and song position. Halo works at any sample rate.

## MIDI

### Notes

| MIDI | What Halo does |
|---|---|
| Note on | Strikes a voice at the note's pitch, as hard as the velocity (and **VELOCITY** knob) says. Any MIDI channel. |
| Note off | Nothing: the note rings out. |
| Pitch bend | ±2 semitones, on all ringing notes. |
| Mod wheel (CC 1) | Adds to the **AMOUNT** of each LFO as far as its **WHEEL** knob allows. |
| Channel or polyphonic aftertouch | Adds to the **AMOUNT** of each LFO as far as its **TOUCH** knob allows. The higher of the two is used. |
| CC 120 (All Sound Off) | Silences Halo at once. |
| CC 121 (Reset All Controllers) | Sets the mod wheel and aftertouch back to zero. |

If many notes arrive at once, Halo strikes up to 16 of them in turn and drops the oldest beyond that.

### MIDI learn

Any knob can be moved by a MIDI CC from a hardware controller or from another plug-in. That includes the four tone
knobs, **POSITION**, **FINE TUNE**, **VELOCITY**, **STRIKE LEVEL**, **VOLUME**, all five **ATTEN** knobs, and each LFO's
**SPEED**, **AMOUNT**, **WHEEL** and **TOUCH**.

1. Right-click the knob and choose **Learn MIDI CC**. A pulsing red ring shows Halo is waiting.
2. Move a knob or fader on your controller (or send the CC). The knob is now linked to that CC.

A CC value of 0 turns the knob fully left and 127 fully right, and the panel follows. Hold the mouse over a learned
knob to see its CC number ("MIDI CC 21 (right-click to change)").

The right-click menu also has:

| Item | What it does |
|---|---|
| **Cancel MIDI learn** | Stops waiting for a CC. |
| **Learn another MIDI CC** | Links the knob to a different CC instead. |
| **Forget MIDI CC n** | Unlinks this knob. |
| **Forget all MIDI CCs** | Unlinks every knob in this copy of Halo. |

- Each CC moves one knob and each knob has one CC. Learning a CC that another knob uses moves it to the new knob.
- Some CCs can't be learned because they have jobs of their own: 0 and 32 (bank select), 1 (mod wheel), 6 and 38
  (data entry), 64 (sustain), 96-101 (RPN/NRPN) and 120-127 (channel mode messages).
- Learned CCs are saved with your project.
- A CC is MIDI, not automation: your DAW records it in the MIDI clip or region.

## Tips

- **Mallets:** **Modal**, **STRUCTURE** a little below 25 %, **BRIGHTNESS** around 40 %, **DAMPING** around 40 %,
  **VOICES 4**.
- **Bells:** **Modal**, **STRUCTURE** high, **BRIGHTNESS** high, **DAMPING** 70 % or more. Use **FREQUENCY** to put
  them up an octave or two.
- **Strummed chords from one key:** **Quantized Chords**, then sweep **STRUCTURE** through the chords. Aim a slow
  LFO at **Structure** (and turn up its **ATTEN**) for chords that change by themselves.
- **Ambient pad:** **String + Reverb**, **DAMPING** high, and a slow S&H LFO on **Position** for shifting stereo.
- **Vibrato on the wheel:** an LFO on **Frequency**, **FREE**, about 5 Hz, **AMOUNT** 0 %, **WHEEL** 30 %; Frequency's
  **ATTEN** at about 40 %.
- **Rhythmic movement:** a **SYNC** LFO with the **Square** shape on **Damping** gives gated, pumping decays in time
  with the song.
- **Metallic FM tones:** **FM Voice**, then an **AUDIO** LFO with **PITCH FOLLOW** on **Frequency**, at a ratio of × 1
  or × 2, with a little Frequency **ATTEN**.
- **Movement that never repeats:** aim one slow LFO at another LFO's **Speed** or **Amount**.

## Troubleshooting

**I hear nothing.**
Halo is silent until it gets its first note. Check that the track sends MIDI to Halo, that **VOLUME** isn't at
**Off**, and that **STRIKE LEVEL** isn't at 0 %.

**The sound stops for a moment every 30 seconds.**
That's the demo. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Notes don't stop when I let go of the key.**
That's how Halo works: every note is a strike. Turn **DAMPING** down for shorter notes.

**I set up an LFO but nothing moves.**
Turn up the **ATTEN** knob of the knob it's aimed at. If the numbered squares next to the knob are grey, those LFOs
are switched off in the LFO bar: click the name there. Also check the LFO's **AMOUNT** isn't at 0 %.

**An LFO aimed at another LFO's Speed has no effect.**
The other LFO is in **SYNC** mode, which locks its speed to the song.

**The sound cut out when I changed VOICES.**
Changing **VOICES** restarts the resonators. Choose it before you play.

**A learned CC doesn't move the knob.**
Check the CC isn't one of those that can't be learned (see [MIDI learn](#midi-learn)). Some DAWs pass CCs to VST3
plug-ins on MIDI channel 1 only: try sending on channel 1.

**The window is too big or too small.**
Choose another size with the **WINDOW** buttons at the top. The size is saved with your project.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/halo/manual/>, with a PDF to
download.

For help with Halo, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Halo is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Halo uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Halo is an independent project, inspired by an open-source Eurorack resonator module: it
is not made, approved or supported by the module's makers, and its panel is its own design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
