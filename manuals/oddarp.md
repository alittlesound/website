# OddArp 1.1.1

*User manual · alittlesound studios*

![The OddArp editor](images/OddArp.png)

OddArp is a probability arpeggiator. Hold a chord and it plays the notes one after another in time with your song,
like a classic arpeggiator, but every note rolls its own dice: it may be skipped, jump an octave, ratchet into
fast repeats, change its length or tie into the next note. Step lanes shape those chances over a loop of up to 32
steps, and **Capture** freezes the last few notes you heard into a loop. It is from the same family as Oddstep.

## At a glance

- **MIDI effect**: notes you play go in, the arpeggio comes out. It makes no sound of its own.
- **Formats**: VST3, Audio Unit (MIDI FX) and CLAP on macOS; VST3 and CLAP on Windows.
- **Ten modes**: Up, Down, Up/Down, Down/Up, Converge, Diverge, As played, Random, Chord, Pinky up.
- **Rate** 1/4 to 1/32 with triplet and dotted values, 1-4 octaves (up, down or up & down), gate, swing,
  velocity as played or fixed, **Hold**, MIDI channel and **Retrigger**.
- **Chance cards**: note chance and velocity variation, octave jumps, ratchets (2-8 repeats, even, accelerating or
  slowing down) and gate changes and ties.
- **Lanes**: 1-32 steps of note chance, octave shift, jump chance, ratchet chance, repeats, gate length, gate
  chance, tie chance and velocity.
- **Seed lock**, **Capture** with **Slip**, dice with a **Dice amount**, **Undo**, **Freeze** and **Revert**.
- **Drag MIDI**: 1-16 bars of the arp as a MIDI clip (full version).
- Follows your DAW's tempo, and keeps running on its own clock when the transport is stopped.
- Window sizes 75 %, 100 %, 150 % and 200 %. Everything is saved with your project.

## Installing

OddArp runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `OddArp-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `OddArp.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `OddArp.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `OddArp.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if OddArp doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `OddArp-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `OddArp.vst3` | `C:\Program Files\Common Files\VST3` |
    | `OddArp.clap` | `C:\Program Files\Common Files\CLAP` |

    `OddArp.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

OddArp is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using OddArp in your DAW](#using-oddarp-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

OddArp is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows under "Odd" in the **OddArp** name at the top left of the editor, and for 2 seconds every 30 seconds no new
notes start, and the notes that are playing end.

**Drag MIDI** is part of the full version. In demo mode, pressing it opens the licence panel instead
("Drag MIDI is part of the full version. Enter your licence key to use it.").

### Entering your key

1. Buy OddArp on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the name (the dot and **OddArp**) at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. OddArp checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of OddArp in your projects.

After that, OddArp works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move OddArp to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the OddArp key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put OddArp in front of an instrument, as described in [Using OddArp in your DAW](#using-oddarp-in-your-daw).
2. Hold a chord on your keyboard. OddArp plays it as a 1/16 arpeggio going up, even with the transport stopped.
    **NOTES IN** shows the keys you hold and the order they play in.
3. Pick a mode in the **ARP** section (try **Up/Down** or **Converge**), and set **Rate** and **Octaves**.
4. In the **CHANCE** section, drag **Chance a note plays** down to about 80 % for gaps, and **Chance a note
    ratchets** up to 20-30 % for bursts of repeats.
5. Click the dice on a chance card, or the dice at the top, to let OddArp pick settings for you.
6. Turn on **Hold** so the arp keeps playing after you let go.
7. When you hear something you like, click **Seed** so it repeats, or **Capture** to loop the last notes you
    heard.
8. Drag **Drag MIDI** into a track to keep it as a MIDI clip (full version).

## The panel

The panel has a header with the global buttons, the **ARP** section at the left, the **CHANCE** section at the
right, the **NOTES IN** strip across the middle and the **LANES** at the bottom.

### Header

From left to right:

| Control | What it does |
|---|---|
| The name (the dot and **OddArp**) | Opens the licence panel (see [Licence key and demo mode](#licence-key-and-demo-mode)). |
| **Undo** | Takes back the last change you made in the panel (up to 64 steps). Greyed out when there is nothing to undo. |
| **Freeze** | Remembers all the settings as they are now (the button shows "Frozen" for a moment). |
| **Revert** | Goes back to the settings you froze. Greyed out until you have pressed **Freeze**. You can undo a Revert. |
| **Init all** | Puts every setting, chance and lane back to a new instance's (the dice seed stays). **Undo** brings it back. |
| **Capture** | Loops the last notes you heard. Click again to let go (see [Seed, Capture and Slip](#seed-capture-and-slip)). |
| Capture length menu | How many steps Capture loops: 2, 3, 4, 5, 6, 7, 8, 12, 16, 24 or 32. Default 16. |
| **Slip** | 0-50 % in steps of 5 %, default 0 %: the chance that a captured step plays fresh dice each time round. |
| **Seed** | Seed lock: every pass plays the same rolls. Red when on. |
| Dice | Randomizes every chance card and every lane, by the **Dice amount**. **Alt-click** (Option-click on the Mac): a new seed instead, which leaves your settings as they are. |
| Size menu | The window size: 75 %, 100 %, 150 % or 200 %. Default 100 % (1200 × 756 pixels). |
| **Drag MIDI** | Drag it into a track for a MIDI clip of the arp (see [Drag MIDI](#drag-midi)). |
| Bars menu | How long the Drag MIDI clip is: 1, 2, 4, 8 or 16 bars. Default 4. |

### ARP

Click a mode to choose it. The cells below it open a menu when you click them, except **Hold** and **Retrigger**,
which switch on and off (red when on).

| Control | Range | What it does |
|---|---|---|
| Mode | Up, Down, Up/Down, Down/Up, Converge, Diverge, As played, Random, Chord, Pinky up; default Up | The order the notes play in (see [Arp modes](#arp-modes)). |
| **Rate** | 1/4, 1/4T, 1/8., 1/8, 1/8T, 1/16., 1/16, 1/16T, 1/32; default 1/16 | How long each step is. T is a triplet, a dot is a dotted value. |
| **Octaves** | 1-4, default 1 | How many octaves the arp covers. |
| **Octave order** | Up, Down, Up & down; default Up | Where the extra octaves go: above, below, or both (first one above, then one below, then two above). |
| **Gate** | 5-100 % in steps of 5 %, default 60 % | How long each note lasts, as a share of a step. |
| **Swing** | 50-75 %, default 50 % | Delays every second step. 50 % is straight; about 66 % is a triplet shuffle; 75 % pushes the off-step half a step late. |
| **Velocity** | As played, Fixed 40, 60, 80, 100 or 127; default As played | **As played**: every note takes the velocity of the key you pressed last. **Fixed**: always that velocity. |
| **Hold** | Off/On, default Off | The arp keeps playing the notes after you let go (see [Hold and Retrigger](#hold-and-retrigger)). |
| **MIDI channel** | Same as in, 1-16; default Same as in | The channel the arp's notes go out on. **Same as in**: the channel of the key you pressed last. |
| **Retrigger** | New chord, Free; default New chord | **New chord**: a new chord (with **Hold** off) starts the arp from its first note. **Free**: the arp keeps its place in the bar. |

### CHANCE

Every step of the arp rolls its own dice against the four chance cards. Each card has a dice button at its top
left. Drag along a slider to set it; for a range slider (two dots), the dot nearer to where you click moves.

**Chance from** (at the top) sets where the chances come from: **Knobs + lanes** (the default), **Knobs only** or
**Lanes only**. See [Lanes](#lanes) for how they combine. In this section the sliders are the "knobs" the lanes
refer to.

**Dice amount** (10-100 %, default 40 %) sets how far every dice button moves things: each value moves that share
of the way from where it is towards a new random value. At 100 % the dice ignore the old settings; at 10 % they
only nudge them.

#### Note

| Control | Range | What it does |
|---|---|---|
| **Chance a note plays** | 0-100 %, default 100 % | Lower it and some steps are skipped, which leaves gaps in the arp. |
| **Velocity variation** | ±0 to ±40, default ±0 | A random spread added to each note's velocity. |

The dice sets **Chance a note plays** towards 40-100 % and **Velocity variation** towards ±0 to ±30.

#### Octave jump

| Control | Range | What it does |
|---|---|---|
| **Chance a note jumps** | 0-100 %, default 0 % | The chance a note jumps up or down by whole octaves. |
| **Jump range (octaves)** | −3 to +3, default −1 to +1 | How far a jump can go. A jump picks one of the octaves in the range at random, never 0. With both ends at 0, no note jumps. |

The dice sets the chance towards 0-60 % and the range towards −2 to +2.

#### Ratchet

| Control | Range | What it does |
|---|---|---|
| **Chance a note ratchets** | 0-100 %, default 0 % | The chance a note becomes a fast burst of repeats within its step. |
| **Repeats (a new count each time)** | 2-8, default 2-3 | How many hits a ratchet has. Each ratchet picks a new count from this range. |
| **Type** | Even, Accel, Decel, Any; default Even | Click to step through. **Even**: evenly spaced hits. **Accel**: the hits get closer together (speeding up). **Decel**: they spread out (slowing down). **Any**: each ratchet picks one of the three. |

Each ratchet hit lasts up to 80 % of its slot, and never longer than the note's gate. The dice sets the chance
towards 0-60 %, the repeats towards 2-5 at the low end and up to 8 at the top, and may change the type.

#### Gate

| Control | Range | What it does |
|---|---|---|
| **Chance the gate changes** | 0-100 %, default 0 % | The chance a note gets a random length from **Gate range** instead of the normal gate. |
| **Gate range** | 5-100 %, default 20-90 % | The lengths a changed gate can take, as a share of a step. |
| **Chance to tie (holds into the next note)** | 0-100 %, default 0 % | The chance a note holds on into the next step, overlapping it a little, so a mono synth plays the two legato. |

The dice sets the gate chance towards 0-80 %, the range towards 5-60 % at the low end and up to 100 % at the top,
and the tie chance towards 0-40 %.

### NOTES IN

A keyboard strip from C1 to B5 shows the notes the arp is playing in red (the keys you hold, plus the ones Hold
keeps). Next to it, **Plays:** lists the first twelve notes of one arp cycle in order, before any dice (in Chord
mode, notes played together are joined with "+"). With nothing held it says "Play or hold some notes".

Note names follow Logic and Live: middle C (MIDI note 60) is C3.

## Arp modes

With the chord C3, E3, G3 held and **Octaves** at 1:

| Mode | Order |
|---|---|
| **Up** | C E G, C E G … |
| **Down** | G E C … |
| **Up/Down** | C E G E … (the top and bottom notes aren't repeated) |
| **Down/Up** | G E C E … |
| **Converge** | lowest, highest, second lowest, second highest … towards the middle |
| **Diverge** | from the middle outwards: the reverse of Converge |
| **As played** | in the order you pressed the keys; a note pressed twice in different octaves keeps both |
| **Random** | a random note of the chord on every step |
| **Chord** | the whole chord on every step (with more octaves: the chord, then the chord an octave higher, and so on) |
| **Pinky up** | each note alternates with the top note: C G E G … |

With more **Octaves**, every mode except As played and Chord sorts all the notes of all the octaves together and
works through them, so Up with 2 octaves plays C3 E3 G3 C4 E4 G4.

## Hold and Retrigger

**Without Hold**, the arp plays the keys you are holding down, and stops when you let go of the last one.

**With Hold**, the notes keep playing after you let go. Pressing a key while no keys are down starts a new chord
that replaces the old one; keys you add while others are still down join the chord. Switching Hold on while you
hold keys keeps those keys.

**Retrigger** decides where the arp starts:

- **New chord** (default): when you start a chord after letting go of all keys, the arp starts again from its first
  note on the next step. With **Hold** on, a new chord takes over at the arp's current place in the pattern.
- **Free**: the arp keeps counting from the start of the song, so its position in the pattern stays tied to the bar,
  whenever you press the keys.

The arp also starts again from the first note when the transport starts or jumps back (a loop or a locate).

## Lanes

The lanes are rows of up to 32 step values that loop on their own, whatever notes you hold. Each arp step moves the
lanes on one step, whether a note plays on it or not. The step playing now has an outline.

### Tabs and steps

| Control | What it does |
|---|---|
| **Note chance** | Shows the **Note chance** lane. |
| **Octave** | Shows the **Octave** and **Jump chance** lanes. |
| **Ratchet** | Shows the **Ratchet chance** and **Repeats** lanes (the tab shown in a new instance). |
| **Gate** | Shows the **Gate length**, **Gate chance** and **Tie chance** lanes. |
| **Velocity** | Shows the **Velocity** lane. |
| Steps button ("16 steps") | How many steps the lanes have before they repeat: 1-32, default 16. Click it for a number pad: type the number or click the keys, then **OK** or **Return** (**Esc** closes it). |
| **1–16** / **17–32** | Which page of steps you see. **17–32** works when the lanes have more than 16 steps. |
| **Init lanes** | Every lane back to a new instance's. |

The number of lane steps is separate from the number of notes you hold. Three notes against 16 lane steps gives a
pattern that shifts against the arp, and only lines up again after 48 steps.

### The lanes

| Lane | Range | Default | What it does |
|---|---|---|---|
| **Note chance** | 0-100 % | 100 | The chance a note plays on that step. |
| **Octave** | −2 to +2 octaves | 0 | A fixed octave shift for that step, drawn up or down from the middle. |
| **Jump chance** | 0-100 % | 100 | The chance of an octave jump on that step. |
| **Ratchet chance** | 0-100 % | 100 | The chance of a ratchet on that step. |
| **Repeats** | 2-8 | 2-3 | The ratchet repeats range for that step (it replaces the card's range). |
| **Gate length** | 5-100 % of a step | 60 | The note length for that step (it replaces the **Gate** setting). |
| **Gate chance** | 0-100 % | 100 | The chance the gate changes on that step. |
| **Tie chance** | 0-100 % | 100 | The chance of a tie on that step. |
| **Velocity** | 10-100 % | 100 | A share of the note's velocity (as played or fixed) for that step. |

### Drawing and lane buttons

- **Click or drag** across the bars to draw values. On **Repeats**, the end of the range nearer to where you click
  moves.
- **Alt-drag** (Option-drag on the Mac) sets every step of the lane to the same value.
- **M** mutes the lane (black when muted). Drawing in a muted lane turns it back on.
- The **dice** next to **M** randomizes that lane's steps by the **Dice amount**, and turns the lane on.
- **Init** under them puts that lane back to a new instance's (it shows "Done" for a moment).

In a new instance only **Note chance**, **Octave** and **Velocity** are on, because at their defaults they change
nothing. The others start muted, since at 100 % they would switch their effect fully on in **Lanes only**.

### Chance from: how lanes and sliders combine

The text next to the lanes explains the current choice:

- **Knobs + lanes** (default): each step's bar scales its slider. A lane at 100 % (or muted) leaves the slider
  working alone; a slider at 100 % makes the bars the chances. For example, **Chance a note ratchets** at 50 % and a
  **Ratchet chance** bar at 50 % gives a 25 % chance on that step.
- **Knobs only**: the lanes are ignored (they are drawn faded); every note rolls the sliders' dice.
- **Lanes only**: each step's bar is the chance itself, and the chance sliders are faded. A muted **Note chance**
  lane means every note plays; the other muted lanes switch their effect off. The other sliders (velocity
  variation, jump range, repeats, ratchet type and gate range) still apply.

The **Octave**, **Repeats**, **Gate length** and **Velocity** lanes aren't chances: whenever they are on (and Chance
from isn't **Knobs only**), they apply as they are.

## Seed, Capture and Slip

OddArp's dice come from a seed. By default every step rolls fresh dice, so the arp never repeats exactly.

**Seed** (seed lock) makes the rolls repeat. The loop of rolls is as long as the lane steps times the notes in one
arp cycle: with 16 lane steps and an Up arp of 3 notes, the whole pattern repeats every 48 steps. With Seed on,
changing a slider or a lane changes what that same roll plays, so you can fine-tune a pattern you like. The dice
button's **Alt-click** (Option-click) gives you a new seed: a new pattern from the same settings.

**Capture** loops the last steps you heard: click it and OddArp keeps replaying the last 2-32 steps (choose how
many in the menu next to it), with their skips, octave jumps, ratchets, gates and ties, as long as you keep holding
the same notes (or Hold keeps them). Click **Capture** again to let go and go back to fresh dice.

**Slip** (0-50 %) lets the captured loop drift: from the second time round, each captured step has that chance of
playing fresh dice instead of its captured roll.

**Seed**, **Capture**, the Capture length and **Slip** aren't part of **Undo**.

## Drag MIDI

**Drag MIDI** turns the arp into a MIDI clip you can drop on any track (full version only).

1. Play or hold the notes you want arpeggiated.
2. Choose the length in the menu next to it: 1, 2, 4, 8 or 16 bars.
3. Press on **Drag MIDI** and drag it onto a MIDI or instrument track in your DAW, then let go.

The clip is the arp of the last notes you played (the last chord that was held or kept by Hold), with all the
current settings, chances and lanes, on the arp's MIDI channel. If you haven't played anything yet, it uses a
C major chord (C3, E3, G3). The file carries the song's tempo and a 4/4 time signature.

With **Capture** on, Drag MIDI exports the captured loop, as you hear it. Without Capture, lock the **Seed** to
export the same notes you heard, and set **Retrigger** to **Free** so they come in the same order. Without either,
the clip rolls its own dice, so it has the same character but not the same notes.

## Using OddArp in your DAW

Notes you play go into OddArp and the arpeggio comes out. It follows your DAW's tempo, and keeps running on its own
clock (at the DAW's tempo) when the transport is stopped, so you can play it without pressing play. While the
transport runs, it locks to the song position.

### Logic Pro (Mac)

Put OddArp in a software instrument track's **MIDI FX** slot: **MIDI FX > Audio Units > alittlesound > OddArp**.
Select the track and play.

### Ableton Live

Use the VST3 version: Live doesn't load Audio Unit MIDI effects, so the AU won't appear there.

1. Load OddArp (VST3) on a MIDI track you play into.
2. On the track with your instrument, set **MIDI From** to that track, and in the box below it choose **OddArp**.
3. Set the instrument track's monitoring to **In** (or arm it) if you don't hear anything, and play.

OddArp has an audio output only so that Live loads it; the output is always silent.

### Bitwig Studio, Reaper and others

Put OddArp on the instrument's track, in front of the instrument: in Bitwig, before the instrument in the device
chain; in Reaper, in the track's FX chain before the instrument. Select the track and play.

## MIDI

- **Notes in**: the notes you play are what the arp plays. They don't pass through on their own. OddArp follows up
  to 32 held notes.
- **Velocity in**: with **Velocity** set to **As played**, the key you pressed last sets the velocity of every arp
  note.
- **Notes out**: the arp's notes go out on the channel of the key you pressed last, or on the channel set in
  **MIDI channel**.
- **Everything else** (controllers, pitch bend, aftertouch and so on) passes straight through.
- **Stopping**: when the transport stops or jumps, OddArp ends the notes it is playing, so nothing hangs.
- **Automation**: **Mode**, **Rate**, **Octaves**, **Gate**, **Hold** and **Seed Lock** are plug-in parameters,
  so your DAW can automate them. Everything else (the chances, lanes, Capture and the other arp settings) is saved
  with your project but can't be automated.

OddArp has no MIDI learn and no preset menu: use **Freeze** and **Revert** while you work, and your DAW's own
preset or channel-strip saving to keep settings.

## Tips

- **A human arp**: **Chance a note plays** at 85-90 % and **Velocity variation** at ±10-15 makes a straight arp
  breathe.
- **Trap-style rolls**: **Rate** 1/16, **Chance a note ratchets** at 15-25 %, **Repeats** 2-4 and **Type** set to
  **Any**.
- **Accents on the beat**: on the **Velocity** lane draw 100 on steps 1, 5, 9 and 13 and 60-70 elsewhere.
- **Acid lines**: a mono synth, **Chance to tie** at 20-30 % and **Gate range** 20-60 % with **Chance the gate
  changes** at 50 %.
- **Odd loops**: set the lanes to 5, 7 or 12 steps so they cycle against the bar.
- **Find, then keep**: leave **Seed** off and play until you hear a phrase you like, then press **Capture** to keep
  it. **Slip** at 10-15 % lets it evolve slowly.
- **Safe experiments**: press **Freeze** before you start rolling dice; **Revert** takes you back.

## Troubleshooting

**I don't hear anything.**
Check that OddArp's notes reach an instrument (see [Using OddArp in your DAW](#using-oddarp-in-your-daw)) and that
you are holding notes, or that **Hold** has kept some: **NOTES IN** shows them. Check **Chance a note plays** and,
in **Lanes only**, the **Note chance** lane.

**The arp keeps playing after I let go.**
**Hold** is on. Switch it off, or press a new chord to replace the held one.

**The pattern never repeats.**
That is the dice. Click **Seed** to make the rolls repeat, or **Capture** to loop what you just heard.

**Some lanes have no effect.**
They are muted (the **M** is black), or **Chance from** is set to **Knobs only**. Drawing in a lane turns it on.

**The arp drops out for a moment every 30 seconds.**
That is demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Drag MIDI opens the licence panel.**
Drag MIDI is part of the full version. Enter your licence key.

**OddArp doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects: use the VST3 version, and check that Live's VST3 plug-in folder is
switched on in its settings.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/oddarp/manual/>, with a PDF to
download.

For help with OddArp, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

OddArp is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

OddArp uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. OddArp is an independent project: its ratchet repeat ranges were inspired by a hardware
synthesizer's arpeggiator, and its Capture by a Eurorack random looping sequencer; it contains no code, text or panel
design from either.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
