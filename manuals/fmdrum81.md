# FMDrum81 1.4.2

*User manual · alittlesound studios*

![The FMDrum81 editor](images/FMDrum81.png)

FMDrum81 is a drum machine plug-in with six FM and virtual-analogue drum voices, four effect buses and a
64-step sequencer. It is built on the open-source LXR-02 firmware by Erica Synths: the firmware's sound engine runs
inside the plug-in, so the voices and effects behave like the hardware's, and the sequencer is built on the
firmware's step engine, extended with per-track play direction (forward, reverse, ping-pong, random), per-step
ratchet chance, following your DAW's song position, and a grid editor for all 16 patterns. FMDrum81 puts every
control on one full-size panel, with no menu diving, and adds randomizers and MIDI export. It follows your DAW's tempo and transport, and every voice can also be played from
MIDI notes.

## At a glance

- **Instrument (drum machine)**: VST3, Audio Unit and CLAP on macOS; VST3 and CLAP on Windows.
- **Six voices**: three FM/virtual-analogue drums, snare/clap, cymbal and hi-hat (closed and open). Each has an
  oscillator, a transient (click) generator, a filter, amp and pitch envelopes, an LFO, velocity modulation, drive
  and bit reduction, all on screen for the selected voice.
- **Four FX buses** (distortion, ring modulator, compressor or delay), each used as an insert or a send, plus a
  **master effect** and a master fader.
- **Sequencer**: 7 tracks × up to 64 steps, 16 patterns. Per step: velocity, note, probability, ratchet (×2 to ×8),
  ratchet chance, micro-timing and two parameter locks. Per track: length, play direction (forward, reverse,
  ping-pong, random) and a Euclidean generator. Shuffle and a song mode.
- **Randomizers** for sounds (per group, per voice, all voices, per FX bus) and beats (per track, all tracks), with
  an amount and **Undo**, and **Init** buttons to start a voice, an FX bus or the whole sound again.
- **64 kit slots** saved with your project; imports and exports LXR-02 kit files (.SND).
- **Export MIDI** and **Drag MIDI**: the current pattern as a MIDI clip (full version).
- **Outputs**: one stereo output, or a main output plus a stereo output for each voice.
- **Window sizes** 75 %, 100 %, 150 % and 200 %. Up to 16 copies in one project.

## Installing

FMDrum81 runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `FMDrum81-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `FMDrum81.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `FMDrum81.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `FMDrum81.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if FMDrum81 doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `FMDrum81-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `FMDrum81.vst3` | `C:\Program Files\Common Files\VST3` |
    | `FMDrum81.clap` | `C:\Program Files\Common Files\CLAP` |

    `FMDrum81.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

FMDrum81 is an instrument: load it on an instrument (MIDI) track.

## Licence key and demo mode

FMDrum81 is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows in place of the version number, next to the **FMDrum81** name at the top left of the editor, and
the sound goes quiet for 2 seconds every 30 seconds, with short fades so it doesn't click. This applies to every
output, including the voices' own outputs.

**Drag MIDI** and **Export MIDI...** are part of the full version. In demo mode, pressing either one opens the
licence panel instead ("Drag MIDI and Export MIDI are part of the full version. Enter your licence key to use
them.").

### Entering your key

1. Buy FMDrum81 on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **FMDrum81** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. FMDrum81 checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of FMDrum81 in your projects.

After that, FMDrum81 works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move FMDrum81 to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the FMDrum81 key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Load FMDrum81 on an instrument track. It opens on kit **01 Initkit** and an empty pattern **01**.
2. Click a few steps in the **Drum 1** row of the sequencer (steps 1, 5, 9 and 13 for a four-on-the-floor kick),
    and a few in the **Snare** and **Hat closed** rows.
3. Press play in your DAW. FMDrum81's sequencer runs whenever your DAW plays, at your DAW's tempo.
4. Click a voice strip at the top left (or a track name) to show that voice in the voice editor, and turn its
    knobs while the pattern plays.
5. For instant ideas, click **All beats** (a new beat on every track) or **All sounds** (new sounds for every
    voice). Set how far they go with **Amount**, and click **Undo** if you don't like the result.
6. Add an effect: in **FX BUSES**, pick **FX1**, choose an effect (**drv**, **rng**, **cmp** or **del**), then
    set a voice's **Out** box to **FX1**.
7. When you like the sound, open the **KIT** menu and choose **Store current sound in this slot**.
8. Drag the **Drag MIDI** button onto a track in your DAW to get the pattern as a MIDI clip (full version).

## The panel

The window has six areas: the top bar, **VOICES** (the mixer), the voice editor in the middle, **FX BUSES** and
**GLOBAL & MORPH** on the right, the **SEQUENCER** at the bottom and **PATTERNS** at the bottom right.

Most sound controls show their value under the knob as a number from 0 to 127. Controls marked ±, such as **Pan**,
**Coarse** and **Fine**, show their value around a centre (for example **+0**). Boxes with a short word in them
(**Sin**, **LP**, **off**) open a list of choices when you click them.

### Top bar

| Control | What it does |
|---|---|
| **FMDrum81** name | Opens the licence panel. The version number (or **DEMO**) is shown next to it. |
| **KIT** **<** / **>** | Load the previous or next kit slot (01 to 64, wrapping round). |
| **KIT** menu | Shows the current slot and its name. Opens the kit list (see [Kits](#kits)). |
| **PATTERN** **<** / **>** and menu | Go to the previous, next or chosen pattern (01 to 16). Like clicking a pattern in **PATTERNS**. |
| **RUN WITH DAW** **On** / **Off** | **On** (default): the sequencer plays whenever your DAW plays. **Off**: the sequencer stays stopped and the voices play only from MIDI notes. |
| **All sounds** (red dice) | Randomizes every voice by the **Amount** set in the voice editor. |
| **All beats** (blue dice) | A new beat on every track of the current pattern. |
| **Export MIDI...** | Saves the current pattern as a MIDI file. |
| **Drag MIDI** | Drag it onto a track in your DAW to drop the current pattern there as a MIDI clip. |
| **75%** **100%** **150%** **200%** | Window size. **100%** is 1200 × 750 points. The size is saved with your project. |

### VOICES

Six strips, one per voice (**1 Drum 1**, **2 Drum 2**, **3 Drum 3**, **4 Snr/Clap**, **5 Cymbal**, **6 Hi-hat**),
then the master strip **MST**. Click anywhere on a strip (outside its controls) to show that voice in the voice
editor; the selected strip has a red outline.

| Control | Range | What it does |
|---|---|---|
| **Pan** | −63 to +64 | Position in the stereo field. |
| Fader | 0 to 127 | The voice's level. Its value is shown under it. The meter next to it shows the voice's level. |
| **M** | on / off | Mutes the voice's sequencer track (both hi-hat tracks on strip 6). A muted voice also ignores incoming MIDI notes. |
| **S** | on / off | Solo: mutes every other track. Click again to unmute them all. |
| Out box (**St1** by default) | **St1**, **St2**, **L1**, **R1**, **L2**, **R2**, **FX1** to **FX4**, **Dir** | Where the voice goes. **St1** is the main mix. **FX1** to **FX4** send the whole voice through that FX bus (insert). **Dir** sends it to its own output (see [Outputs](#outputs)). **St2**, **L1**, **R1**, **L2** and **R2** are the LXR-02's other hardware outputs: in FMDrum81 they play on the main output (see [St2, L1, R1, L2 and R2](#st2-l1-r1-l2-and-r2)). |
| Red dice | | Randomizes this voice's sound. |
| Blue dice | | A new beat for this voice's track (both hi-hat tracks on strip 6). |
| **Send** knob | 0 to 127 | How much of the voice goes to an FX bus in Send mode. |
| Send bus box | **FX1** to **FX4** | Which bus the send goes to. |

The **MST** strip:

| Control | Range | What it does |
|---|---|---|
| **Insert** button | | Shows the master effect's name (**off** until you choose one). Click it to edit the master effect in **FX BUSES** (the **MST** tab). |
| Fader | −inf to about +6 dB, default **+0.0 dB** | The master level of the main output. The stereo meter shows the main output after the fader. |

The master effect and fader work on the main output (**main out 1-2 only**). Voices sent to their own outputs
(**Dir**) don't go through them.

The meters show −48 dB to 0 dB and turn red above −6 dB.

### The voice editor

The middle of the window shows the voice selected in **VOICES** (or the track selected in the sequencer), with its
name at the top, for example **Voice 1 Drum 1**. Its controls are in cards; each card has a red dice at its top
right that randomizes just that card.

| Control | Range | What it does |
|---|---|---|
| **Amount** | 0 to 100 %, default 50 % | How far every randomizer goes (sound and beat randomizers alike). Saved with your project. |
| **Randomize voice** | | Randomizes the selected voice. |
| **Init** | | Puts the selected voice back to its starting sound: every card, its level and its pan. Its **MIDI ch**, **Note**, Out box and send bus stay as they are. |
| **Undo** | | Undoes the last randomization or **Init** (up to 64 steps back). It doesn't undo knob moves. |

The cards are different for each kind of voice:

| Card | Drum 1, 2, 3 | Snare / Clap | Cymbal | Hi-hat |
|---|---|---|---|---|
| **Oscillator** | ✓ | ✓, with **Noise** and **Mix** | ✓ | ✓ |
| **Amp envelope** | ✓ | ✓, with **Repeat** | ✓, with **Repeat** | ✓, with **Decay cl** and **Decay op** |
| **Pitch & velocity** | ✓ | ✓ | | |
| **Velocity** | | | ✓ | ✓ |
| **FM** | ✓ | | | |
| **Mod oscillators** | | | ✓ | ✓ |
| **Transient** | ✓ | ✓ | ✓ | ✓ |
| **Filter** | ✓ | ✓ | ✓ | ✓ |
| **LFO** | ✓ | ✓ | ✓ | ✓ |
| **Output** | ✓ | ✓ | ✓ | ✓, with **MIDI ch op** and **Note op** |

#### Oscillator

| Control | Range | What it does |
|---|---|---|
| **Coarse** | −60 to +67 | The voice's pitch, in coarse steps. |
| **Fine** | −63 to +64 | Fine tuning. |
| **Wave** | **Sin**, **Tri**, **Saw**, **Rec**, **Noi**, **PWM** | The oscillator's waveform: sine, triangle, sawtooth, rectangle, noise or pulse. |
| **PWM** | 0 to 127 | Pulse width, for the **PWM** wave. |
| **Noise** (snare/clap) | 0 to 127 | The colour (frequency) of the snare's noise. |
| **Mix** (snare/clap) | 0 to 127 | The balance between the oscillator and the noise. |

#### Amp envelope

| Control | Range | What it does |
|---|---|---|
| **Attack** | 0 to 127 | How fast the sound fades in. |
| **Decay** | 0 to 127 | How long it takes to die away. |
| **Decay cl** / **Decay op** (hi-hat) | 0 to 127 | The decay of the closed and of the open hi-hat. |
| **Slope** | 0 to 127 | The shape of the envelope's curve. |
| **Repeat** (snare/clap, cymbal) | 0 to 127 | Repeats the start of the envelope, for clap-like hits. |

#### Pitch & velocity (drums and snare/clap)

| Control | Range | What it does |
|---|---|---|
| **Decay** | 0 to 127 | How long the pitch sweep lasts. |
| **Slope** | 0 to 127 | The shape of the pitch sweep. |
| **Amount** (first) | 0 to 127 | How far the pitch sweeps: the "boom" of a kick, the "pew" of a tom. |
| **Dest** | **off** or one of this voice's parameters | What velocity changes, besides the level. |
| **Amount** (second) | 0 to 127 | How much velocity changes **Dest**. |
| **Vel>Vol** | **off** / **on** | When on, velocity also sets the voice's level. |

The cymbal and hi-hat have the last three (**Dest**, **Amount**, **Vel>Vol**) in their **Velocity** card.

#### FM (drums 1 to 3)

| Control | Range | What it does |
|---|---|---|
| **Amount** | 0 to 127 | How much the modulator changes the oscillator. |
| **Freq** | −60 to +67 | The modulator's frequency. |
| **Wave** | **Sin**, **Tri**, **Saw**, **Rec**, **Noi**, **PWM** | The modulator's waveform. |
| **Mode** | **FM** / **Mix** | **FM**: the modulator modulates the oscillator's frequency. **Mix**: the two are mixed instead. |

#### Mod oscillators (cymbal and hi-hat)

The metallic sounds come from three oscillators. These controls set the second and third.

| Control | Range | What it does |
|---|---|---|
| **Osc2 freq**, **Osc3 freq** | −60 to +67 | Their frequencies. |
| **Osc2 gain**, **Osc3 gain** | 0 to 127 | How strongly each one modulates. |
| **Wave**, **Wave** | **Sin**, **Tri**, **Saw**, **Rec**, **Noi**, **PWM** | The waveform of oscillator 2 and of oscillator 3. |

#### Transient

A short click or attack sample at the start of each hit.

| Control | Range | What it does |
|---|---|---|
| **Wave** | **Snp**, **Ofs**, **Clk**, **Ck2**, **Tik**, **Kik**, **Rim**, **Drp**, **Hat**, **Clp**, **Kk2**, **Snr**, **Tom**, **Sp2** | Which transient. |
| **Volume** | 0 to 127 | Its level. 0 turns it off. |
| **Freq** | 0 to 127 | Its pitch. |

#### Filter

| Control | Range | What it does |
|---|---|---|
| **Freq** | 0 to 127 | Cutoff frequency. |
| **Reso** | 0 to 127 | Resonance. |
| **Type** | **LP**, **HP**, **BP**, **UBP**, **Nch**, **Pek**, **LP2**, **off** | Low-pass, high-pass, band-pass, unity-gain band-pass, notch, peak, a second low-pass, or no filter. |
| **Drive** | 0 to 127 | Overdrive into the filter. |

#### LFO

Each voice has its own LFO, and it can modulate any voice, not just its own.

| Control | Range | What it does |
|---|---|---|
| **Rate** | 0 to 127 | Speed, when **Sync** is off. |
| **Sync** | **off**, **4/1**, **2/1**, **1/1**, **1/2**, **1/3**, **1/4**, **1/6**, **1/8**, **12**, **16**, **32** | Locks the LFO to the tempo, at that note length. |
| **Amount** | 0 to 127 | Depth. 0 turns the LFO off. |
| **Wave** | **sin**, **tri**, **sup**, **sdn**, **sqr**, **rnd**, **xup**, **xdn** | Sine, triangle, saw up, saw down, square, random, and two exponential ramps (up and down). |
| **Retrig** | **off**, **v1** to **v6** | Restarts the LFO each time that voice plays. |
| **Offset** | 0 to 127 | The point in its cycle where the LFO starts when it restarts. |
| **Voice** | 1 to 6 | Which voice the LFO modulates. |
| **Target** | **off** or a parameter of that voice | What it modulates. Choose **Voice** first: the list shows that voice's parameters. |

#### Output

| Control | Range | What it does |
|---|---|---|
| **Bit rate** | 0 to 127 | Lo-fi crunch: lower values reduce the voice's sample rate. 127 is clean. |
| **Drive** | 0 to 127 | Distortion on the voice. |
| **MIDI ch** | 1 to 16, default 1 | The MIDI channel the voice listens on (and sends on). See [MIDI](#midi). |
| **Note** | **any** or a note | The MIDI note that plays the voice. See [MIDI](#midi). |
| **MIDI ch op**, **Note op** (hi-hat) | as above | The same for the open hi-hat. |

**MIDI ch** and **Note** belong to the project, not to a kit: loading a kit doesn't change them.

### FX BUSES

The panel shows one bus at a time. Click a tab to choose it: **FX1** to **FX4**, or **MST** for the master effect.
Each tab shows its effect's name under it, with **(s)** when the bus is in Send mode. The red dice at the top right
randomizes the shown effect's settings (not its type, output or mode). The **Init** button next to it puts the
shown bus back to its starting settings, type, output and mode included; **Undo** brings them back.

| Control | What it does |
|---|---|
| **Mode** **Send** / **Insert** | **Insert** (default): voices whose Out box is set to this bus go through it completely, and **Dry/wet** sets the mix. **Send**: voices feed the bus with their **Send** knob and stay dry on their own output; only the effect comes back, at the level of the **Return** knob. |
| Effect buttons **off** **drv** **rng** **cmp** **del** | The bus's effect: none, distortion, ring modulator, compressor or delay. |
| **Out** | Where the bus goes: **St1** (main mix), or **St2**, **L1**, **R1**, **L2**, **R2**, which also play on the main output. |
| **Dry/wet** (Insert) / **Return** (Send) | 0 to 100. |

The effects' own controls (0 to 127 unless a list is given):

| Effect | Controls |
|---|---|
| **drv** (distortion) | **Type** (**tub**, **fld**, **clp**: tube, wavefolder, clipper), **Drive**, **Color**, **Tone**, **Volume** |
| **rng** (ring modulator) | **Wave** (**Sin**, **Tri**, **Saw**, **Rec**, **Noi**, **PWM**), **Freq** |
| **cmp** (compressor) | **Ratio** (**1:1**, **2:1**, **3:1**, **4:1**, **6:1**, **8:1**), **Attack**, **Release**, **Thresh**, **Gain** |
| **del** (delay) | **Type** (**Del**: delay, **Pp**: ping-pong), **Time**, **Range**, **Tone**, **Feedback** |

**FX1** is the LXR-02's own effect bus: its settings are part of the kit, and they can be parameter-locked and
morphed. **FX2**, **FX3**, **FX4** and the master effect are FMDrum81 additions: they are saved with your project
but not in kits, and can't be locked or morphed.

**MST** is the master insert, on the whole main mix (**Master insert, on the whole main mix**). It has no Mode or
Out: it always feeds the master fader.

### GLOBAL & MORPH

| Control | Range | What it does |
|---|---|---|
| **Shuffle** | 0 to 127 | Swing: delays every second sixteenth. |
| **Roll rate** | list | The speed of the LXR-02's roll (a held repeat of one voice). FMDrum81 has no roll button, so it doesn't change what you hear; it is kept so kits match the hardware. |
| **Bit rate** | 0 to 127 | Lo-fi crunch on all voices at once. 127 is clean. |
| **Morph** | 0 to 255 | Blends the current sound toward the kit chosen in **Morph kit**. 0 is the current sound. Attack and decay times blend smoothly, so a long decay shortens gradually instead of holding and then cutting off. |
| **Morph kit** | 0 to 63 | The kit slot that **Morph** blends toward. It counts from 0: 0 is slot 01 and 63 is slot 64 (the slot number in the kit menu minus one). Saved with the kit. |
| **Import kit file...** | | Loads an LXR-02 kit file (.SND) into the current kit slot and plays it. |
| **Export kit file...** | | Stores the current sound in the current slot, then saves it as a .SND kit file. |

**Tempo follows your DAW**: FMDrum81 has no tempo control of its own.

## Kits

A kit is a whole sound: every voice-editor setting of all six voices, their levels, pans and outputs, and FX1. The
**KIT** menu in the top bar lists the actions first, then 16 slots, then the four banks of slots:

| Menu item | What it does |
|---|---|
| **Store current sound in this slot** | Saves the current sound in the slot shown in the **KIT** box. |
| **Rename this slot...** | Names the slot (up to 8 characters). |
| **Init sound (all six voices and FX1)** | Puts all six voices and FX1 back to the init kit's sound. **Undo** brings your sound back. Each voice's **MIDI ch**, **Note**, Out box and send bus stay as they are. |
| **Import LXR-02 kit file (.SND)...** | Loads a kit file into the current slot and plays it. |
| **Export kit file (.SND)...** | Stores the current sound in the current slot, then saves it as a kit file. |
| A slot (**01** to **64**, 16 at a time) | Loads that kit. The menu opens on the bank that holds the current slot. |
| **Slots 01-16**, **Slots 17-32**, **Slots 33-48**, **Slots 49-64** | Opens the menu again on that bank of 16 slots. The bank shown is ticked. |

Every slot starts with the init kit (**Initkit**). The kit slots are saved with your project, so each project has
its own 64. To use a kit in another project, export it as a .SND file and import it there.

On a Mac, the import and export dialogs open in **Music → FMDrum81 Kits**, a folder FMDrum81 makes for your kit
files. If a kit file can't be read or saved, FMDrum81 shows a message with the file's path and the reason.

On a Mac, if a file won't save to your Desktop, Documents or Downloads folder, save it somewhere else, such as
your Music folder or an external drive. macOS's privacy settings can stop a plug-in from writing to those three
folders. To allow it, go to **System Settings → Privacy & Security → Files and Folders** and allow your DAW.

Loading a kit, with the menu or the **<** **>** buttons, replaces the current sound, and **Undo** doesn't bring it
back: store your sound first. Changing pattern doesn't change the kit.

## The sequencer

The sequencer has **7 tracks**: **Drum 1**, **Drum 2**, **Drum 3**, **Snare**, **Cymbal**, **Hat closed** and
**Hat open**. The hi-hat voice has two tracks, one for the closed and one for the open hat.

It plays whenever your DAW plays (with **RUN WITH DAW** on), locked to your DAW's tempo and position: start the DAW
in the middle of a bar and the pattern starts at the right step; loops and jumps are followed too. It has no play
button of its own.

### The step grid

Each row is a track; each box is a step. The grid shows as many steps as the pattern's longest track, in groups of
16, so a 16-step pattern shows 16 wide steps.

- **Click** a step to turn it on or off. It also selects the step (blue outline) and its track, and shows the
  track's voice in the voice editor. A new step gets velocity 100.
- **Drag** along a row to paint steps on (or off, if the first one you clicked was on).
- **Alt-click** (**Option-click** on a Mac) selects a step without turning it on or off.

What the steps show:

| Mark | Meaning |
|---|---|
| Brightness of a red step | Its velocity: brighter is louder. |
| Small bars at the top left | A ratchet (the more bars, the more repeats). |
| Triangle at the top right | Probability under 100 %. |
| Blue dot at the bottom | A parameter lock. |
| Dark red steps | The track is muted. |
| Darker boxes | Steps past this track's length: they don't play. |
| White outline | The step playing now. |

To the left of each row:

| Control | What it does |
|---|---|
| Track name | Click to select the track (and show its voice). **Right-click** (or **Ctrl-click**) to mute or unmute just this track. The red bar turns grey when it's muted. |
| Direction box (**fwd**) | The track's play direction (below). |
| Blue dice | A new beat for this track. |

### Track settings

The line above the grid works on the selected track (**Track:** shows which).

| Control | Range | What it does |
|---|---|---|
| **Length** | 1 to 64, default 16 | How many steps the track plays before it starts again. Tracks can have different lengths, for polyrhythms. |
| **All lanes** | on / off | When lit, changing **Length** changes every track of the pattern. |
| **Direction** | **fwd**, **rev**, **p-p**, **rnd** | Forward, reverse, ping-pong (back and forth) or random steps. |
| **Euclid hits** | 1 to 64, default 4 | Fills the track with this many hits spread as evenly as possible over its length. |
| **Rotate** | 0 to 63 | Shifts that Euclidean pattern along the track. |
| **Copy to...** | a track | Copies the selected track (steps, direction and ratchet chances) to another track of the pattern. |
| **Clear** | | Clears the selected track and sets its direction back to **fwd**. |

**Euclid hits** and **Rotate** rewrite the selected track's steps as soon as you change them. They keep the last
numbers you used, whichever track is selected.

### Step settings

The line under the grid (**STEP** *n* and the track name) shows the selected step.

| Control | Range | What it does |
|---|---|---|
| **Vel** | 1 to 127 | Velocity. |
| **Note** | C-1 to G9, default **C4** | The step's pitch. **C4** plays the voice at its set pitch; other notes play it higher or lower. |
| **Prob** | 0 to 100 % | The chance that the step plays. |
| **Ratchet** | **off**, **x2**, **x3**, **x4**, **x6**, **x8** | Plays the step as a quick burst of 2 to 8 hits. |
| **Ratchet chance** | 0 to 100 % | The chance that the ratchet happens. When it doesn't, the step plays once. |
| **Shift** | −7 to +7 | Micro-timing: moves the step earlier or later, in eighths of a step. |
| **Decay** | **off**, 0 to 127 | A quick way to change the amp decay on this step only (closed or open decay on the hi-hat tracks). **off** uses the kit's decay. It uses **Lock 1** if that's free, otherwise **Lock 2**. |
| **Lock 1**, **Lock 2** | **off** or a parameter | Parameter locks: the chosen parameter jumps to the value in the **=** box on this step. |
| **=** | 0 to 127, default 64 | The lock's value. |

### Editing values in the sequencer

The value boxes in the sequencer (**Length**, **Vel**, **Prob** and the others):

- **Drag** up or down to change the value. Hold **Shift** for fine steps.
- Use the **scroll wheel** to change it one step at a time.
- **Double-click** to go back to the default (shown in the tables above).
- **Click** a box with a list (**Direction**, **Ratchet**, **Lock 1**, **Lock 2**) to choose from the list.

### Patterns

**PATTERNS** at the bottom right shows patterns **01** to **16**. Patterns with steps in them are lighter than empty
ones. The playing pattern is red.

- **Click** a pattern to switch to it. While the DAW plays, the new pattern waits (dotted outline) and starts when
  the current pattern ends (at the end of its longest track). When the DAW is stopped, it switches at once.
- The sequencer always shows and edits the playing pattern (**SEQUENCER - PATTERN** *nn*).
- **Copy to...** copies the current pattern to another one.
- **Clear pattern** clears the current pattern.

The **PATTERN** box in the top bar does the same as clicking a pattern here.

### Song mode

The row under the step settings chains patterns into a song.

| Control | What it does |
|---|---|
| **Song mode** | When lit, the patterns play in the order of the song list instead of repeating the current pattern. |
| **Add pattern to song** | Adds the current pattern to the end of the list (up to 64 entries). |
| **Clear song** | Empties the list. |
| **Song:** | The list, for example **Song: 01 01 02 03**. |

The song starts as **01**. With **Song mode** on, after the last pattern in the list the sequencer stops; stop and
start your DAW to play it again.

## Randomizers

Red dice change sounds; blue dice change beats. All of them use the **Amount** slider in the voice editor, and
**Undo** takes back each one, up to 64 steps. To start a sound again from scratch, use **Init** (see
[The voice editor](#the-voice-editor)).

| Button | What it changes |
|---|---|
| Red dice on a card | That card's controls for the selected voice. |
| **Randomize voice**, red dice on a voice strip | One voice: all its cards, and its pan a little. |
| **All sounds** | All six voices. |
| Red dice in **FX BUSES** | The shown bus's effect settings. |
| Blue dice on a voice strip or a track row | A new beat on that track (both hi-hat tracks from strip 6). |
| **All beats** | A new beat on every track of the current pattern. The closed and open hat never land on the same step. |

**How sound randomizing works.** Each knob moves from where it is toward a random value: at 50 % it goes halfway,
at 100 % all the way. The random values stay within a range that keeps a drum sound a drum: short attacks, decays
that aren't too long, moderate FM, resonance, LFO depth and drive, little bit crush, and tuning that moves only a
little from where it is. Lists and switches jump to a random choice, with **Amount** as the chance that they do;
some (the filter type, FM mode, pitch destination) change only now and then. An LFO's **Target** changes only with
the LFO card's own dice, not with **Randomize voice** or **All sounds**. The randomizers never touch the voices' levels, **Out** boxes, send buses, **MIDI ch**, **Note**, the LFOs' **Voice**,
the FX type, output and mode, or the master fader.

**How beat randomizing works.** A new beat replaces the track's steps up to its length. Each track has its own
style: kicks on the downbeats, the snare on the backbeat, busy closed hats, sparse open hats and cymbal. Higher
**Amount** gives denser, more varied beats, with more velocity variation, some ghost notes with a probability under
100 %, and now and then a ratchet on the snare, toms or closed hat. Probability, ratchets, shift and locks are reset
on the new steps.

## Export and drag MIDI

**Drag MIDI** and **Export MIDI...** turn the current pattern into a one-track MIDI clip:

- Each track's hits are on the voice's **Note** (or, where **Note** is **any**, the default note in the table under
  [MIDI](#midi)), at each step's velocity.
- The clip is as long as the pattern's longest track; shorter tracks repeat to fill it.
- Ratchets are written as their separate hits, and **Shift** moves the notes as it does when playing.
- **rev** and **p-p** tracks are written in that order; **rnd** tracks are written forward.
- Every step is written, whatever its probability or ratchet chance.
- Muted tracks are left out.
- The clip carries your DAW's current tempo.

**Drag MIDI**: press on the button and drag onto a track or the arrangement in your DAW. **Export MIDI...** asks
where to save the file. Both need a licence key: in demo mode they open the licence panel. If the file can't be
saved, FMDrum81 shows a message with its path and the reason. On a Mac, if it won't save to your Desktop,
Documents or Downloads folder, see [Kits](#kits): the same applies here.

Play the clip back into FMDrum81 with **RUN WITH DAW** set to **Off** (or the sequencer's pattern cleared) so the
pattern doesn't play twice.

## Outputs

FMDrum81 has a stereo main output and, when you load it as a multi-output instrument, a stereo output for each
voice: **Main**, **Drum 1**, **Drum 2**, **Drum 3**, **Snare-Clap**, **Cymbal** and **Hi-hat**.

- Set a voice's Out box to **Dir** to send it to its own output. It then skips the FX buses, its send, the master
  effect and the master fader.
- If that output isn't connected in your DAW (or you loaded the stereo version), a **Dir** voice plays on the main
  output.
- Everything else (**St1**, **St2**, **L1**, **R1**, **L2**, **R2** and the FX buses) plays on the main output.

### St2, L1, R1, L2 and R2

These Out choices are the LXR-02 hardware's output jacks: **St1** is its main stereo output, **St2** its second
stereo output, and **L1**, **R1**, **L2** and **R2** the left or right side of output 1 or 2 used as a mono output
(for example, the kick alone into its own mixer channel).

FMDrum81 has no such jacks and no second stereo output, so a voice set to **St2** or **L1** to **R2** plays on the
main output, the same as **St1** (the Out box's tooltip says so too). The Out choices that change something in
FMDrum81 are:

- **St1**: the main mix.
- **FX1** to **FX4**: the whole voice goes through that FX bus (insert).
- **Dir**: the voice's own output (see above).

The hardware choices are kept so LXR-02 kit files (.SND) go both ways unchanged. A hardware kit with a voice on
**L1** imports with that voice still on **L1**, and exports with it still on **L1**, so on the LXR-02 it plays from
the L1 jack again.

**FX2**, **FX3**, **FX4** and **Dir** exist only in FMDrum81: the LXR-02's Out menu doesn't have them. Before you
export a kit for the hardware, set those voices to **St1** or **FX1**.

## Using FMDrum81 in your DAW

FMDrum81 plays its sequencer whenever your DAW plays, so you can simply load it and press play. To play it from MIDI
clips instead, see [MIDI](#midi).

### Logic Pro

1. Create a **Software Instrument** track and choose **AU Instruments > alittlesound > FMDrum81**. Choose the
    **Stereo** version for one output, or the multi-output version to use the voices' own outputs.
2. For separate outputs: set a voice's Out box to **Dir**, then in the Mixer click the **+** button on FMDrum81's
    channel strip to add an aux for each output.
3. Press play.

### Ableton Live

1. Drag **FMDrum81** (VST3) onto a MIDI track.
2. For separate outputs: set a voice's Out box to **Dir**. Create an audio track, set its **Audio From** to
    FMDrum81's track and, in the menu below, choose the output (**Drum 1**, **Snare-Clap** and so on). Set its
    **Monitor** to **In**.
3. Press play.

### Bitwig Studio, Reaper and others

Load FMDrum81 (VST3 or CLAP) on an instrument track and press play. For separate outputs, set voices to **Dir** and
use your DAW's way of routing a plug-in's extra outputs to their own tracks or channels.

### Automation

Every sound control (all voice-editor controls, the voice levels, pans, outputs and sends, all FX bus controls, the
master fader, **Shuffle**, **Roll rate**, **Bit rate**, **Morph** and **Morph kit**) and **RUN WITH DAW** are plug-in parameters, so you can
automate them. The sequencer's settings (steps, track and step settings) and the kit and pattern choice aren't.

## MIDI

### Playing the voices

Each voice listens on its **MIDI ch** (default **1** for all) and plays when it gets its **Note**:

| Voice | Default note | Shown in the Note box as |
|---|---|---|
| Drum 1 | 36 | C3 |
| Drum 2 | 45 | A3 |
| Drum 3 | 48 | C4 |
| Snare / Clap | 38 | D3 |
| Cymbal | 49 | C#4 |
| Hi-hat closed | 42 | F#3 |
| Hi-hat open | 46 | A#3 |

These are the General MIDI drum notes (kick, low tom, high tom, snare, crash, closed and open hat), so most drum
clips play the right voices. Go by the note number: DAWs name octaves differently, and so does the **Note** box.

- A note that matches plays the voice at its set pitch, with the note's velocity.
- Set **Note** to **any** to make every note on that channel play the voice, with the note setting the pitch: play
  a voice melodically from one channel.
- Give voices different **MIDI ch** settings to play them from separate MIDI tracks.
- Voices on a muted track don't respond to notes.
- Notes play whether or not the sequencer is running. Set **RUN WITH DAW** to **Off** to play FMDrum81 only from
  MIDI.

### MIDI out

FMDrum81 also sends the notes its sequencer plays (and the notes you play into it) to its MIDI output, on each
voice's **MIDI ch** and **Note**. In DAWs that pass on an instrument's MIDI output, you can record that onto
another track.

### Controllers

FMDrum81 has no MIDI learn. To control its sounds from a hardware controller, use your DAW's own controller
assignment (Logic's Controller Assignments, Live's MIDI Map, and so on) on its parameters.

## Tips

- **Start from the dice.** Click **All sounds** at 30 % Amount a few times to nudge the init kit into something new,
  then **Store current sound in this slot**.
- **Polyrhythms**: give the hats a **Length** of 12 or 7 while the kick stays at 16, or set the cymbal's
  **Direction** to **rnd**.
- **Euclidean grooves**: on an empty track, try 16 steps with 5 hits, or 12 steps with 7 hits, and move **Rotate**
  until it sits right against the kick.
- **Ratchet chance** at 30 to 50 % on hat steps with **x3** or **x4** gives rolls that come and go.
- **Parameter locks**: lock the snare's filter **Freq** low on one step, or a drum's **Coarse** up on the last step
  of a bar, for fills without extra patterns.
- **Shift** a snare step by −1 or −2 for a laid-back feel; use **Shuffle** for swing on the whole pattern.
- **Send vs insert**: put a delay on **FX2** in **Send** mode and turn up the **Send** knob of the snare and hats
  only; keep a distortion on **FX1** as an insert on the kick.
- **One LFO, another voice**: an LFO on voice 1 can modulate the hi-hat's filter (**Voice** 6, **Target** a filter
  parameter), synced to **1/1**.
- **LXR-02 owners**: import your .SND kits with **Import kit file...** and export FMDrum81 kits to load on the
  hardware.

## Troubleshooting

**I press play but hear nothing.**
Check that the pattern has steps, that **RUN WITH DAW** is **On**, that the tracks aren't muted (**M**, or a grey
bar next to the track name), and that the faders and the master fader are up. A voice set to **Dir** plays on its
own output: check that output in your DAW. In the demo, the sound pauses for 2 seconds every 30 seconds.

**Drag MIDI or Export MIDI opens the licence panel.**
Drag MIDI and Export MIDI are part of the full version. Enter your licence key (see
[Licence key and demo mode](#licence-key-and-demo-mode)).

**A kit or MIDI file won't save (Mac).**
macOS's privacy settings can stop a plug-in from writing to your Desktop, Documents and Downloads folders. Save it
somewhere else, such as your Music folder or an external drive, or go to **System Settings → Privacy & Security →
Files and Folders** and allow your DAW.

**The sequencer doesn't run on its own.**
It isn't meant to: it follows your DAW's transport. Press play in the DAW.

**My MIDI clip plays the pattern twice, or doubles the hits.**
The sequencer and the clip are both playing. Set **RUN WITH DAW** to **Off**, or clear the pattern.

**Notes from my clip don't play the right voices.**
Check each voice's **MIDI ch** and **Note** (in the **Output** card), and go by the note number, not its name.

**I loaded a kit and lost my sound.**
Loading a kit replaces the current sound and can't be undone. Store your sound in a slot first
(**Store current sound in this slot**).

**A new pattern doesn't start straight away.**
While the DAW plays, a pattern you choose waits until the current pattern ends.

**The panel says "All 16 FMDrum81 engines in this session are in use."**
Up to 16 copies of FMDrum81 can run in one project. Remove a copy and open this one again.

**The window is too big or too small.**
Use the **75%**, **100%**, **150%** and **200%** buttons at the top right.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/fmdrum81/manual/>, with a PDF to
download.

For help with FMDrum81, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

FMDrum81 is **free software**, licensed under the **GNU General Public License, version 3** (GPL-3.0-only). The full
licence text is in `LICENSE` in the download. You may copy, share and change FMDrum81 under the terms of that
licence. Buying FMDrum81 gets you a licence key that removes the demo limits described in
[Licence key and demo mode](#licence-key-and-demo-mode); it doesn't take away any of the freedoms the GPL gives you.

FMDrum81's sound engine is a modified version of the LXR-02 drum machine firmware, and its sequencer is built on
that firmware's step engine, extended for the plug-in; the firmware is also under the GPL. Who wrote which part, and the other open-source components FMDrum81 includes with their licences,
are listed in `NOTICE.md` in the download.

**No warranty.** FMDrum81 comes with no warranty, to the extent permitted by law, as the GPL sets out in sections 15
and 16 of `LICENSE`.

**Source code.** FMDrum81's complete source code is available at
<https://github.com/alittlesound/fmdrum81-terrain-source>.

**Not official, not affiliated.** FMDrum81 is **not** official Erica Synths software and is not made, approved or
supported by Erica Synths. "Erica Synths", "LXR" and "LXR-02" are trademarks of Erica Synths; FMDrum81 uses them only
to say truthfully where its engine comes from and that it reads LXR-02 kit files. FMDrum81's panel is its own
design.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
