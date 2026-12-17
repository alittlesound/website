# Alloy 1.2.1

*User manual · alittlesound studios*

![The Alloy editor](images/Alloy.png)

Alloy is a modal synthesis voice. Instead of oscillators and filters it models something being played: an exciter
(a bow, a breath of air, a strike) sets a resonating body ringing (a plate, a string, a set of strings tuned to a
chord), and a built-in reverb places it in a space. It is inspired by an open-source Eurorack modal synthesis module.
Use it for bowed metal, blown glass, struck wood, plucked strings, eerie drones and slowly evolving textures, with
sixteen LFOs that can move the sound, play the voice, and modulate each other.

## At a glance

- **Instrument**: VST3, Audio Unit and CLAP on the Mac; VST3 and CLAP on Windows.
- One voice (monophonic), played from MIDI or from the panel's **PLAY** and **HOLD** buttons.
- Three exciters you can mix: **BOW**, **BLOW** and **STRIKE**, each with its own timbre controls.
- Four resonator models: **Modal**, **String**, **Sympathetic Strings** and **Dark Voice** (the module's hidden
  two-oscillator voice).
- Stereo width and reverb in one knob, **SPACE**.
- Sixteen LFOs (sine, triangle, square, saw, sample and hold) in a drawer under the panel, free-running, synced to
  your DAW's tempo, or at audio rate, with Pitch Follow. An LFO can even play the voice.
- LFOs can modulate other LFOs' Amount and Speed. The mod wheel and aftertouch can raise any LFO's Amount.
- Live modulation display on every knob an LFO moves.
- MIDI learn on every knob, **Init all**, **Randomize all**, four window sizes.

## Installing

Alloy runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Alloy-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Alloy.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Alloy.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Alloy.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Alloy doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Alloy-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Alloy.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Alloy.clap` | `C:\Program Files\Common Files\CLAP` |

    `Alloy.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Alloy is an instrument: load it on an instrument (MIDI) track.

## Licence key and demo mode

Alloy is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **ALITTLESOUND** name at the top left of the editor, and the sound goes quiet for 2 seconds
every 30 seconds, with short fades so it doesn't click.

### Entering your key

1. Buy Alloy on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **ALITTLESOUND** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Alloy checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Alloy in your projects.

After that, Alloy works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Alloy to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Alloy key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load Alloy on an instrument track and play a note, or click the big **PLAY** button. You hear the default patch:
    the **Modal** resonator, struck. Alloy is silent until the first note.
2. Turn **STRIKE** down to 0 % and **BOW** up to about 60 %, then hold a note: now the plate is bowed, and sounds
    for as long as you hold the key.
3. Try **BLOW** instead of (or as well as) **BOW** for a breathy, blown sound.
4. Turn **GEOMETRY** and **BRIGHTNESS** to change the body, from wood to glass and from plate to bell. Turn
    **DAMPING** up for a longer ring and **SPACE** up for width and reverb.
5. Click the other models at the top of **RESONATOR** (**String**, **Sympathetic Strings**, **Dark Voice**). The small
    grey hint under each control's name shows its job in the chosen model.
6. Click **LFOs** at the bottom left to open the LFO drawer. On **LFO 1**, choose **Destination > Sound >
    Brightness**. Then turn the small **ATT** knob next to **BRIGHTNESS**: the LFO starts moving it, and a light dot
    rides the knob's ring.
7. Not sure where to start? Click **Randomize all** at the top right; Alloy keeps the result playable.

## The panel

From left to right: the rail with **PLAY**, **HOLD** and **NEW NOTE**; the **EXCITER** (what sets the resonator
ringing), laid out in columns; the **RESONATOR**. Underneath is the LFO bar and drawer.

Each control sits on its own card with its name, a short grey hint of what it does in the chosen model, the knob,
its value in teal, and, where it has one, its attenuverter (**− ATT +**). The numbered squares at the bottom of a card
show which LFOs are aimed at that control (see [Seeing the modulation](#seeing-the-modulation)).

### Using the knobs

- **Drag** a knob up or down to turn it.
- **Double-click** a knob to put it back to its default.
- Hold **Shift** while dragging for finer steps. The mouse wheel turns a knob too.
- **Right-click** a knob for MIDI learn (see [MIDI learn](#midi-learn)).

### Top bar

| Control | What it does |
|---|---|
| **ALITTLESOUND** | Opens the licence panel (see [Licence key and demo mode](#licence-key-and-demo-mode)). **DEMO** shows next to it until a key is entered. |
| **Init all** | Puts every setting back to its default, LFOs included. Click once: it turns into **Click to confirm**. Click again within 3 seconds to do it. |
| **WINDOW 75% / 100% / 150% / 200%** | The size of the editor window. 100% is the default. The size is saved with your project. |
| **Randomize all** (dice) | New random settings for the model, the sound knobs, the attenuverters and all sixteen LFOs (see [Randomizing and starting again](#randomizing-and-starting-again)). |

### The rail: PLAY, HOLD, NEW NOTE

| Control | Choices | Default | What it does |
|---|---|---|---|
| **PLAY** | | | Plays the last note you played (or middle C if you haven't played one yet), for 0.6 seconds, as if at velocity 100. Handy for trying sounds without a keyboard. |
| **HOLD** | Off, On | Off | Keeps the voice sounding, as if a key were held down for ever. Turning it on (with no key down) starts the note. With **BOW** or **BLOW** up you get an endless drone; play notes over it to change its pitch. Click again to let go. |
| **NEW NOTE** (while one is held) | Strike again, Slur | Strike again | What a new note does while another key is still down (or **HOLD** is on). **Strike again**: every note excites the resonator afresh. **Slur**: the new note only changes the pitch, and the excitation carries on, for legato lines. |

The LFO squares under **PLAY** show which LFOs are playing the voice (see [An LFO can play the voice](#an-lfo-can-play-the-voice)).

**PLAY** and **HOLD** aren't saved: a project always opens silent.

### The exciter

The exciter is laid out in four columns. The first holds **CONTOUR**, **VELOCITY** and **STRENGTH**, which act on
all the exciters. The other three are the **bow** column, the **blow** column (pink) and the **strike** column
(teal), each with its level at the top and its timbre controls below. You can mix all three.

| Control | Hint | Range | Default | What it does |
|---|---|---|---|---|
| **CONTOUR** | pluck › sustain | 0 to 100 % | 50 % | The envelope of the bow and blow exciters. To the left, a swell that dies away even while you hold the key, longer as you turn up towards 40 %. Between 40 and 60 % a sustain level fades in. To the right, the bow and blow sustain fully while the key is held, with quicker swells towards 100 %. |
| **VELOCITY** | key response | 0 to 100 % | 50 % | How far key velocity moves **STRENGTH**. Velocity 100 leaves **STRENGTH** where its knob is; harder notes push it up, softer ones down. At 0 % velocity does nothing. |
| **STRENGTH** | accent | -15 to +15 dB | 0.0 dB | The accent: how hard all three exciters drive the resonator, like playing an acoustic instrument harder or softer. |
| **BOW** | bowing | 0 to 100 % | 0 % | The level of the bow: a continuous friction exciter that sounds while the key is held. |
| **BOW TIMBRE** | bow grain | 0 to 100 % | 50 % | The grain of the bow, from smooth to scratchy. |
| **BLOW** | breath noise | 0 to 100 % | 0 % | The level of the breath: air noise blown into the resonator. Above about two-thirds a blown-pipe resonance joins in, for flute- and reed-like tones. |
| **FLOW** | air colour | 0 to 100 % | 50 % | The colour and movement of the air flow. |
| **BLOW TIMBRE** | air pitch | 0 to 100 % | 50 % | The pitch and colour of the breath noise. |
| **STRIKE** | hit level | 0 to 100 % | 80 % | The level of the strike: a single hit at the start of each note. Above 80 % some of the bare hit is mixed into the output, for more attack and click. |
| **MALLET** | kind of hit | 0 to 100 % | 50 % | What hits the resonator. From left to right: recorded mallet and stick hits, a modelled mallet, a plectrum (a pluck), and bouncing particles (rattles and scrapes). |
| **STRIKE TIMBRE** | hard · bright | 0 to 100 % | 50 % | How hard and bright the hit is. |

**FLOW**, **MALLET** and the three timbre knobs each have an attenuverter (**− ATT +**, -100 to +100 %, default 0 %)
for the LFOs.

### The resonator

| Control | Hint | Range | Default | What it does |
|---|---|---|---|---|
| Model buttons | | Modal, String, Sympathetic Strings, Dark Voice | Modal | The kind of resonating body. See [The resonator models](#the-resonator-models). |
| **GEOMETRY** | depends on the model | 0 to 100 % | 25 % | The shape of the body: plate to bell, string stiffness, the chord, or the filter shape. |
| **BRIGHTNESS** | wood › glass | 0 to 100 % | 55 % | How bright the body is: dull and wooden to the left, ringing and glassy to the right. |
| **DAMPING** | short › long ring | 0 to 100 % | 60 % | How long the body rings after the exciter stops. |
| **POSITION** | where it's hit | 0 to 100 % | 30 % | Where the body is excited, which changes which partials sound. |
| **SPACE** | width › reverb | 0 to 100 % | 55 % | Stereo width, then reverb (below). |
| **FM** | LFO pitch depth | -100 to +100 % | 0 % | How far the LFOs aimed at **FM (Pitch)** move the pitch, up to 5 octaves each way. |
| **COARSE** | semitones | -30 to +30 st | 0 st | Transposes Alloy in semitones. |
| **FINE** | ± 2 semitones | -2.00 to +2.00 st | 0.00 st | Fine tuning, up to two semitones each way, finer near the centre. |
| **VOLUME** | output | Off (-60 dB) to +6 dB | 0.0 dB | The output level. Turned fully left it reads **Off**. |

**GEOMETRY**, **BRIGHTNESS**, **DAMPING**, **POSITION** and **SPACE** each have an attenuverter (**− ATT +**, -100 to
+100 %, default 0 %) for the LFOs.

**SPACE** in more detail:

- At the very bottom (below about 10 %), the left output carries the bare exciter and the right output the
  resonator. Pan or split them in your DAW for a raw, close sound.
- From about 10 % up, both sides carry the resonator, and the stereo image gets wider.
- From about 60 % up, reverb joins in, growing larger towards 100 %.
- An LFO on **SPACE** can push it past the top of the knob. Near the very top of that extra range the reverb
  freezes: it holds what it has and lets nothing new in, for an endless shimmer.

### The LFO bar and drawer

The bar along the bottom is always there:

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the LFO drawer. The window grows to make room. Whether the drawer is open is saved with your project. |
| The names in the bar | One name for each control (or LFO) that has LFOs aimed at it, with the numbers of those LFOs. Click a name to switch those LFOs off; click again to switch them back on. Their settings stay, so you can compare the sound with and without them. A switched-off name is grey and crossed through. |
| **… of 16 in use** | How many LFOs are aimed somewhere. |
| **Randomize LFOs** (dice) | New random settings for all sixteen LFOs. |

The drawer holds sixteen LFO cards in two rows, described in [The LFOs](#the-lfos).

## The resonator models

The grey hints under the controls' names change with the model, so the panel always tells you what each control
does.

### Modal

A modal resonator: a set of tuned partials, like a struck or bowed plate, bar or bell.

- **GEOMETRY** (plate › bell) changes the spread of the partials: towards the left, plates and bars; towards the
  right, the clangorous partials of bells.
- **BRIGHTNESS**, **DAMPING** and **POSITION** work as described above.

### String

A single string, bowed, blown, plucked or struck.

- **GEOMETRY** (stiffness) changes how stiff the string is: low settings give a clean string, higher settings a
  stiffer, more inharmonic, piano-wire or metallic tone.

### Sympathetic Strings

Five strings tuned to a chord on the note you play, ringing together.

- **GEOMETRY** (chord) chooses the chord, in eleven steps from left to right: octaves, minor 7th, minor, minor add 9,
  minor add 11, fifths, major add 11, major add 9, major, major 7th, sus4.

### Dark Voice

A hidden extra voice: two oscillators that modulate each other, through a filter, instead of an exciter and a
resonator. Most controls get new jobs, and their hints change to show them:

| Control | Job in Dark Voice |
|---|---|
| **BLOW** | osc 1 level |
| **FLOW** | osc 1 ratio |
| **BLOW TIMBRE** | osc 1 FM |
| **STRIKE** | osc 2 level |
| **MALLET** | osc 2 ratio |
| **STRIKE TIMBRE** | osc 2 FM |
| **BOW** | osc 2 detune |
| **BOW TIMBRE** | feedback |
| **GEOMETRY** | filter shape |
| **BRIGHTNESS** | filter cutoff |
| **DAMPING** | filter envelope |
| **POSITION** | stereo motion |

**CONTOUR**, **VELOCITY**, **STRENGTH**, **SPACE**, the tuning knobs and **VOLUME** keep their usual jobs. The default
**STRIKE** of 80 % with **BLOW** at 0 % gives you oscillator 2 alone; bring up **BLOW** to hear oscillator 1 too.

## Playing Alloy

- **One voice.** Alloy plays one note at a time. When you play a new note while holding another, the voice moves to
  the new note. Let go of it and the voice goes back to the most recent key you're still holding (the pitch changes;
  the note isn't struck again).
- **Strike again or slur.** With **NEW NOTE** at **Strike again**, every note excites the resonator afresh. With
  **Slur**, a note played while another key is down (or while **HOLD** is on) only changes the pitch.
- **Glide.** Very small pitch changes (less than about half a semitone, such as pitch bend) glide smoothly; larger
  ones jump straight to the new note.
- **The exciters and the key.** **STRIKE** hits once at the start of the note. **BOW** and **BLOW** sound while
  the key is held, shaped by **CONTOUR**. After you let go, the body rings on as **DAMPING** allows.
- **Sustain pedal** (CC 64) holds notes as if their keys were still down.
- **Velocity** moves **STRENGTH**, as far as the **VELOCITY** knob allows.
- **Pitch bend** is ±2 semitones.

## The LFOs

Click **LFOs** in the bar to open the drawer. There are sixteen LFOs, each on its own card. An LFO does nothing until
you give it a destination.

### An LFO card

| Control | Range | Default | What it does |
|---|---|---|---|
| **LFO 1** … **LFO 16** dice | | | Randomizes this LFO. |
| Destination | None, Sound, LFO 1-16 | None | What the LFO moves. **Sound** opens a list: **FM (Pitch)**, **Bow Timbre**, **Flow**, **Blow Timbre**, **Mallet**, **Strike Timbre**, **Geometry**, **Brightness**, **Damping**, **Position**, **Space**, **Strength** and **Play**. **LFO 1** … **LFO 16** (every LFO but this one) each open **Amount** and **Speed**, to modulate that LFO. |
| Shape buttons | Sine, Triangle, Square, Saw, S&H | Sine | The wave. Hold the mouse over a button to see its name. **S&H** (sample and hold) jumps to a new random value every cycle. |
| **FREE / SYNC / AUDIO** | | FREE | How the speed is set (below). |
| A note under the mode buttons | | | A reminder of how the chosen destination works: "depth set by its ATT knob", "depth set by the FM knob", "adds to the Strength knob", "plays while the wave is high", "moves that LFO's amount" or "moves that LFO's speed". |
| **PITCH FOLLOW** | Off, On | Off | Shown instead of the note in **AUDIO** mode. On, the LFO runs at a multiple of the note you play. |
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
| **AUDIO** with **PITCH FOLLOW** on | **RATIO** | × 0.125, × 0.25, × 0.5, × 0.75, × 1, × 1.25, × 1.5, × 2, × 2.5, × 3, × 4, × 5, × 6, × 8 the pitch of the note you play (the default is × 2) |

- In **SYNC** mode the LFO follows your DAW's tempo. While the transport runs it is locked to the song position, so
  it lines up with the bars every time you play the song. While the transport is stopped it runs freely at the
  tempo.
- **AUDIO** mode is fast enough to be heard as a tone of its own: on **FM (Pitch)** it gives FM sidebands, on other
  destinations a buzzing, ring-modulated texture. With **PITCH FOLLOW** the effect keeps the same character on every
  note.

### How an LFO reaches a control

How far an LFO moves its destination depends on the LFO's **AMOUNT** and, for most destinations, on a depth knob on
the panel:

| Destination | Depth knob |
|---|---|
| **Bow Timbre**, **Flow**, **Blow Timbre**, **Mallet**, **Strike Timbre**, **Geometry**, **Brightness**, **Damping**, **Position**, **Space** | That control's **− ATT +** knob. |
| **FM (Pitch)** | The **FM** knob. |
| **Strength** | None: the LFO adds to the **STRENGTH** knob directly. At **AMOUNT** 100 % it moves it by up to half its travel each way. |
| **Play** | None (see below). |

- With the depth knob at 0, LFOs aimed there do nothing. Their squares are outlined, not filled, as a reminder.
- The depth knobs have a gentle curve around the centre, for fine control of small amounts:

  | ATT or FM | ATT: how far an LFO at **AMOUNT** 100 % moves the control, each way | FM: how far it moves the pitch, each way |
  |---|---|---|
  | 25 % | about 6 % | about 0.2 semitones |
  | 50 % | 25 % | about 4 semitones |
  | 75 % | about 56 % | about 19 semitones |
  | 100 % | 100 % | 60 semitones (5 octaves) |

- Turning the depth knob to the left gives the same amounts with the LFO upside down.
- **LFOs add up.** Several LFOs aimed at the same destination are added together, so you can combine a slow drift
  with a fast wobble. A control can't go past the ends of its travel (except **SPACE**, as described above).
- The live dot for **FM (Pitch)** rides the **COARSE** knob, and its squares are on the **FM** card.

### An LFO can play the voice

Aim an LFO at **Play** and it plays the voice like a key: the voice sounds while the wave is above its centre line,
and is struck again each time the wave rises past it, even while you hold a key. It plays the last note you played
(or middle C).

- A **SYNC** LFO with the **Square** shape gives rhythmic re-strikes in time with the song.
- **S&H** gives random, irregular hits.
- Several LFOs on **Play** are added together first, so they can make more complex rhythms.

### LFOs that modulate LFOs

Choose **LFO n > Amount** or **Speed** as the destination to have one LFO modulate another.

- At **AMOUNT** 100 % the modulating LFO moves the other LFO's **AMOUNT** or **SPEED** knob by up to half its travel
  each way.
- No attenuverter is needed: the modulating LFO's own **AMOUNT** sets the depth.
- A synced LFO's speed can't be modulated: it stays locked to the song. Squares for such an LFO are drawn outlined.
- LFOs can modulate each other in a loop (LFO 1 moves LFO 2, LFO 2 moves LFO 1). That is fine, and good for
  unpredictable, organic movement.
- The names in the LFO bar include **LFO 1** … **LFO 16** when other LFOs are aimed at them, and clicking one
  switches those LFOs off and on, like the controls' names.

### Mod wheel and aftertouch

Each LFO's **WHEEL** and **TOUCH** knobs set how much the mod wheel and aftertouch add to its **AMOUNT**. With the
wheel fully up, **WHEEL** at 40 % adds 40 % to **AMOUNT** (never past 100 %).

Set **AMOUNT** to 0 % and **WHEEL** up, and the LFO only works when you push the wheel: classic vibrato or growl on
the wheel. Aftertouch is the higher of channel pressure and polyphonic pressure.

### Seeing the modulation

- **Squares on a card:** **LFO** and one small numbered square for each LFO aimed at that control. Filled: the LFO is
  moving it. Outlined: the depth knob is at 0, so the LFO has no effect yet. Grey: those LFOs are switched off in the
  LFO bar. Hold the mouse over them for a reminder.
- **The live dot and band:** while audio runs, a light dot rides the ring of each knob an LFO is moving, showing
  where the LFOs are pushing it right now, over a faint band that shows how far they can reach. The LFOs' **AMOUNT**
  and **SPEED** knobs show the same when other LFOs, the mod wheel or aftertouch move them.
- **The dot on the shape:** on each LFO card a dot rides the chosen wave, showing where the LFO is in its cycle. It
  isn't shown in **AUDIO** mode, which is too fast to follow.

## Randomizing and starting again

| Button | What it does |
|---|---|
| **Randomize all** (top bar) | A new random sound that stays playable (below). |
| **Randomize LFOs** (LFO bar) | New random settings for all sixteen LFOs. |
| Dice on an LFO card | New random settings for that LFO. |
| **Init all** (top bar, click twice) | Every setting back to its default, LFOs and the LFO bar's switches included. Learned MIDI CCs and the window size stay. |

**Randomize all** chooses a model and new settings for the exciter, the resonator, the attenuverters and all
sixteen LFOs, and keeps the result playable:

- There is always something to set the resonator ringing: usually a strike (40 to 100 %), sometimes a bow (30 to
  90 %) or a breath (20 to 80 %) as well, and a bow whenever there is no strike.
- **DAMPING** stays between 20 and 85 %, short of endless ringing, and **SPACE** between 10 and 80 %, short of a
  wash. **BRIGHTNESS** stays between 20 and 90 %.
- The attenuverters stay modest (within ±60 %), and **FM** the least (within ±40 %), so the sound keeps its shape.
- It leaves **COARSE**, **FINE**, **STRENGTH**, **VELOCITY**, **VOLUME**, **NEW NOTE** and the LFOs' **WHEEL** and
  **TOUCH** alone.

A randomized LFO gets a random destination from the **Sound** list (which includes **Play** and **Strength**), a
random shape and speed, and an **AMOUNT** between 10 and 100 %. It is mostly **FREE** or **SYNC**; about one time in
six it is **AUDIO**, half of those with **PITCH FOLLOW**. Remember that most destinations need their **ATT** knob (or
**FM**) turned away from 0: **Randomize LFOs** alone may seem to do little if those are at 0. **Randomize all** sets
them for you.

Every change is reported to your DAW, as if you had turned the knobs.

## Saving sounds

Alloy has no preset browser of its own. Everything is saved with your project: every knob and button (except
**PLAY** and **HOLD**), the LFOs, the LFO bar's on/off switches, the MIDI CCs you have learned, the window size and
whether the drawer is open. To keep a sound for other projects, use your DAW's own way of saving plug-in presets
(for example the **Save As…** item in Logic's plug-in header, or saving a preset or rack in Ableton Live).

All of Alloy's settings can be automated in your DAW, including the LFOs' settings and the bar's on/off switches
(named "LFOs to Brightness", "LFOs to LFO 3" and so on). Automating **Play** or **Hold** works like pressing the
buttons.

## Using Alloy in your DAW

Alloy is an instrument with a stereo output. It has no audio input.

- **Logic Pro:** create a **Software Instrument** track and choose **AU Instruments > alittlesound > Alloy** in the
  instrument slot.
- **Ableton Live:** drag Alloy from **Plug-ins** in the browser onto a MIDI track (or double-click it with a MIDI
  track selected).
- **Bitwig Studio, Reaper and others:** add Alloy to an instrument track as you would any other instrument (VST3 or
  CLAP).

The **SYNC** LFOs follow your DAW's tempo and song position. Alloy works at any sample rate.

## MIDI

### Notes and controllers

| MIDI | What Alloy does |
|---|---|
| Note on | Plays the note (see [Playing Alloy](#playing-alloy)). Any MIDI channel. |
| Note off | Lets go of the key: bow and blow stop as **CONTOUR** says, and the body rings out. |
| Velocity | Moves **STRENGTH**, as far as the **VELOCITY** knob allows. Velocity 100 leaves it where the knob is. |
| Pitch bend | ±2 semitones. |
| Mod wheel (CC 1) | Adds to the **AMOUNT** of each LFO as far as its **WHEEL** knob allows. |
| Channel or polyphonic aftertouch | Adds to the **AMOUNT** of each LFO as far as its **TOUCH** knob allows. The higher of the two is used. |
| Sustain pedal (CC 64) | Holds notes after you let go of the keys. |
| CC 120 (All Sound Off) | Silences Alloy at once, lets go of every key and turns **HOLD** off. |
| CC 121 (Reset All Controllers) | Sets the mod wheel and aftertouch back to zero. |
| CC 123 (All Notes Off) | Lets go of every key and the sustain pedal. |

### MIDI learn

Any knob can be moved by a MIDI CC from a hardware controller or from another plug-in. That includes every knob on
the panel (the attenuverters and **FM** too) and each LFO's **SPEED**, **AMOUNT**, **WHEEL** and **TOUCH**.

1. Right-click the knob and choose **Learn MIDI CC**. A pulsing red ring shows Alloy is waiting.
2. Move a knob or fader on your controller (or send the CC). The knob is now linked to that CC.

A CC value of 0 turns the knob fully left and 127 fully right, and the panel follows. Hold the mouse over a learned
knob to see its CC number ("MIDI CC 21 (right-click to change)").

The right-click menu also has:

| Item | What it does |
|---|---|
| **Cancel MIDI learn** | Stops waiting for a CC. |
| **Learn another MIDI CC** | Links the knob to a different CC instead. |
| **Forget MIDI CC n** | Unlinks this knob. |
| **Forget all MIDI CCs** | Unlinks every knob in this copy of Alloy. |

- Each CC moves one knob and each knob has one CC. Learning a CC that another knob uses moves it to the new knob.
- Some CCs can't be learned because they have jobs of their own: 0 and 32 (bank select), 1 (mod wheel), 6 and 38
  (data entry), 64 (sustain), 96-101 (RPN/NRPN) and 120-127 (channel mode messages).
- Learned CCs are saved with your project. **Init all** doesn't forget them.
- A CC is MIDI, not automation: your DAW records it in the MIDI clip or region.

## Tips

- **Bowed metal:** **Modal**, **STRIKE** 0 %, **BOW** 60-80 %, **CONTOUR** at the right, **GEOMETRY** high,
  **DAMPING** high. Hold notes and let them swell.
- **Blown glass:** **BLOW** up past two-thirds for the pipe resonance, **BRIGHTNESS** high, a slow LFO on **Flow**
  (with its **ATT** turned up).
- **Plucked strings:** **String** model, **STRIKE** up, **MALLET** towards the plectrum (around two-thirds),
  **DAMPING** to taste.
- **Strummed chords from one key:** **Sympathetic Strings**, pick a chord with **GEOMETRY**, and put a **SYNC**
  **Square** LFO on **Play** for rhythmic strums.
- **Endless drone:** **BOW** or **BLOW** up, **CONTOUR** at the right, **HOLD** on, then play notes with **NEW NOTE**
  at **Slur** to move the drone's pitch.
- **Vibrato on the wheel:** an LFO on **FM (Pitch)**, **FREE**, about 5 Hz, **AMOUNT** 0 %, **WHEEL** 30 %, with **FM**
  at about 35 %.
- **Expressive playing:** an LFO on **Strength** with **AMOUNT** 0 % and **TOUCH** up, so pressing harder into the key
  swells the sound.
- **Close and raw:** turn **SPACE** to 0 and listen to the right output alone for the dry resonator, or the left for
  the bare exciter.

## Troubleshooting

**I hear nothing.**
Alloy is silent until it gets its first note. Check that the track sends MIDI to Alloy, that **VOLUME** isn't at
**Off**, and that at least one of **BOW**, **BLOW** and **STRIKE** is up. Try **PLAY**.

**The sound stops for a moment every 30 seconds.**
That's the demo. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Only one note plays at a time.**
Alloy has one voice. Use several copies of Alloy for chords, or the
**Sympathetic Strings** model for chords from one note.

**A new note doesn't strike again.**
**NEW NOTE** is at **Slur**, or **HOLD** is on. Choose **Strike again**, or turn **HOLD** off.

**The sound never stops.**
**HOLD** is on, the sustain pedal is down, or an LFO is aimed at **Play**. Click **HOLD**, lift the pedal, or check
the LFO bar for a **Play** name and click it to switch those LFOs off.

**I set up an LFO but nothing moves.**
Turn up the **ATT** knob of the control it's aimed at (or **FM** for pitch). If the numbered squares are grey, those
LFOs are switched off in the LFO bar: click the name there. Also check the LFO's **AMOUNT** isn't at 0 %.

**An LFO aimed at another LFO's Speed has no effect.**
The other LFO is in **SYNC** mode, which locks its speed to the song.

**The left and right sides sound completely different.**
**SPACE** is at or near 0: the left side then carries the bare exciter. Turn **SPACE** up past about 10 %.

**A learned CC doesn't move the knob.**
Check the CC isn't one of those that can't be learned (see [MIDI learn](#midi-learn)). Some DAWs pass CCs to VST3
plug-ins on MIDI channel 1 only: try sending on channel 1.

**The window is too big or too small.**
Choose another size with the **WINDOW** buttons at the top. The size is saved with your project.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/alloy/manual/>, with a PDF to
download.

For help with Alloy, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Alloy is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Alloy uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Alloy is an independent project, inspired by an open-source Eurorack modal synthesis
module: it is not made, approved or supported by the module's makers, and its panel is its own design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
