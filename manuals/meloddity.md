# Meloddity 1.1.1

*User manual · alittlesound studios*

![The Meloddity editor](images/Meloddity.png)

Meloddity is a MIDI effect that writes melodies with dice. Twelve faders set how likely each note of the octave
is, four rhythm knobs shape the note lengths, rests and ties, and the dice roll a melody from them. The same dice
play the same phrase every time round the loop, so you can shape a roll you like with the faders and knobs, or let
it roll fresh dice every loop. The way its faders, rhythm knobs and dice work was inspired by a Eurorack
stochastic sequencer module (Meloddity is not made or endorsed by that module's maker).

## At a glance

- **MIDI effect**: it plays MIDI notes into an instrument; it makes no sound of its own.
- **Formats**: VST3, Audio Unit (MIDI FX) and CLAP on macOS; VST3 and CLAP on Windows.
- **Melody**: twelve note faders counted from the key's root, a Low/High range, a key and eleven scales,
  and **Transpose from keys** (play a key and the melody moves to it).
- **Rhythm**: note value from 1/1 to 1/32, **Variation** (longer or shorter notes, triplets and 1/32 if you
  allow them), **Legato** (ties) and **Rest**.
- **Velocity variation** around a base velocity, and **Harmony**: a chance of a second note a 3rd, 4th, 5th, 6th
  or octave above, in the key's scale.
- **Four LFOs**, one on each rhythm knob, synced to the song or free in Hz.
- **Dice** for the melody, the rhythm and the LFOs, or all at once; **Realtime** rolls new dice every loop.
- Pattern length 2 to 64 sixteenths, locked to the song position.
- **Drag MIDI**: a 1-16 bar MIDI clip of exactly what Meloddity plays (full version).
- Window sizes 75 %, 100 %, 150 % and 200 %. Every setting is saved with your project, and the dice are too.

## Installing

Meloddity runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Meloddity-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS
    opens it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Meloddity.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Meloddity.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Meloddity.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Meloddity doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Meloddity-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's
    an **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Meloddity.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Meloddity.clap` | `C:\Program Files\Common Files\CLAP` |

    `Meloddity.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Meloddity is a MIDI effect: it makes MIDI for an instrument, it doesn't make sound. See
[Using Meloddity in your DAW](#using-meloddity-in-your-daw) for where it goes in each DAW.

## Licence key and demo mode

Meloddity is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **Meloddity** logo at the top left of the editor, and for 2 seconds every 30 seconds no
new notes start, and the notes that are playing end.

**Drag MIDI** is part of the full version. In demo mode, pressing it opens the licence panel instead
("Drag MIDI is part of the full version. Enter your licence key to use it.").

### Entering your key

1. Buy Meloddity on the alittlesound website. Your licence key comes by email after checkout (from Polar, the
    shop that handles the payment), and it is also in your Polar account.
2. In the editor, click the **Meloddity** logo at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Meloddity checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Meloddity in your projects.

After that, Meloddity works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Meloddity to a new one, open the licence panel on the
old computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is
gone, deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each
computer needs its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Meloddity key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Meloddity in front of an instrument, as described in
    [Using Meloddity in your DAW](#using-meloddity-in-your-daw). A plucky synth or a piano is a good first choice.
2. Press play in your DAW. Meloddity plays only while the transport runs. The default patch plays sixteenth
    notes in C major between C2 and C4.
3. Watch **NOW PLAYING** and the lights above the faders: they show which note is sounding.
4. Click **Dice melody** until you hear a phrase you like. Then raise or lower single faders to make notes more or
    less likely, and move **Low** and **High** to set the range.
5. Click **Dice rhythm** for new lengths, rests and ties, or turn **Variation**, **Legato** and **Rest** yourself.
6. Pick your song's key and scale in the **KEY** section.
7. Set **Length** to how long the phrase should be before it repeats (16 = one bar of 4/4).
8. When you're happy, drag **Drag MIDI** into a track to keep the phrase as a MIDI clip (full version).

## The panel

The panel has a header and five sections: **MELODY** and **KEY** at the top, **PATTERN** across the middle,
**RHYTHM** and **VELOCITY & HARMONY** below it, and **LFOS** at the bottom.

How the controls work:

- **Faders**: click or drag up and down. Double-click for the default.
- **Knobs**: drag up or down (hold **Shift** for finer steps), or use the mouse wheel. Double-click for the
  default.
- **Cells with a small arrow** (Key, Scale, Shape, synced Rate and so on): click for a menu.
- **Number cells** (Base velocity, Amount, Phase, free Rate): drag up or down (hold **Shift** for finer steps).
  Double-click for the default.
- **On/off buttons and cells** (Realtime, Triplets, 1/32, Transpose, LFO On): click to switch. They turn dark
  green when on.
- Hold the mouse over most buttons to see a short tooltip.

### Header

| Control | Range | What it does |
|---|---|---|
| **Meloddity** logo | | Opens the licence panel (see [Licence key and demo mode](#licence-key-and-demo-mode)). |
| **Out ch** | 1-16, default 1 | The MIDI channel Meloddity's notes go out on. Click for a menu. |
| **Dice all** | | Rolls new melody, rhythm and LFO dice at once: the same as **Dice melody**, **Dice rhythm** and **Dice LFOs** together. |
| **Window** | 75 %, 100 %, 150 %, 200 %; default 100 % | The size of the editor. At 100 % it is 1200 × 972 pixels. |
| **Drag MIDI** | | Drag it into a track for a MIDI clip of what Meloddity plays (see [Drag MIDI](#drag-midi)). |
| Bars menu | 1, 2, 4, 8 or 16 bars; default 4 | How long the Drag MIDI clip is. |

### MELODY

The twelve note faders set the chance that each note is picked. They count from the key's root: the first fader is
always the root, and its name changes with the key (in D, the faders read D, Eb, E and so on). Faders for notes
outside the scale are shaded darker, but they still work. The light above a fader is lit while its note sounds.

| Control | Range | What it does |
|---|---|---|
| Note faders (12) | 0-100 % | How likely that note is. Defaults, from the root up: 80, 0, 40, 0, 60, 30, 0, 70, 0, 40, 0, 20 % (in C: C, D, E, F, G, A and B, with C and G the strongest). |
| **Low** | C0 to C7, default C2 | The lowest note Meloddity plays. |
| **High** | C0 to C7, default C4 | The highest note Meloddity plays. |
| **Realtime** | on/off, default off | New melody dice every time round the loop (see [Dice and Realtime](#dice-and-realtime)). |
| **Dice melody** | | New fader settings, a new range and new melody dice. |

How a note is picked: Meloddity looks at every note between **Low** and **High** and weighs each one by its
fader. So the faders are relative: two faders at 50 % are as likely as each other, and a fader at 100 % is twice as
likely as one at 50 %. A note that falls in the range twice (in two octaves) gets two chances. If every fader in the
range is at 0 %, nothing plays.

If you set **Low** above **High**, Meloddity simply swaps them.

Note names follow Logic and Live: middle C (MIDI note 60) is C3.

### RANGE

**Low** and **High** sit at the right of the MELODY section under **RANGE** (see the table above). A narrow range
(an octave or less) gives tight, hook-like lines; a wide one gives leaps.

### KEY

| Control | Range | What it does |
|---|---|---|
| **Key** | C to B, default C | The key. The faders count from its root, so changing the key moves the whole melody with it. |
| **Scale** | Major, Minor, Dorian, Phrygian, Lydian, Mixolydian, Locrian, Harmonic minor, Melodic minor, Major pentatonic, Minor pentatonic; default Major | The scale used for Harmony, the shading of the faders and Dice melody. Picking a scale moves the faders into it (below). |
| **Transpose** | Off/On, default Off | **Transpose from keys**: the key you play becomes the melody's root. |
| **From channel** | Any, 1-16; default Any | Which MIDI channel the transposing keys come in on. |
| **Transposed by** | | Shows how far the melody is moved, and the root it is in now (for example "+5 (F)"), or "off". |

**Picking a scale moves the faders.** When you choose a new scale in the panel, each step of the old scale hands
its fader value to the same step of the new one: from Major to Minor, the major 3rd's value moves to the minor
3rd, the major 6th's to the minor 6th, and so on. Between scales with a different number of notes (to or from a
pentatonic), and for a raised fader outside the old scale, the value moves to the nearest note of the new scale;
where two land on one fader, the larger stays. Every fader outside the new scale ends at 0 %. So the melody stays in
the scale that Harmony uses. You can still raise an out-of-scale fader afterwards for a passing note. Changing
the key doesn't need this: the faders already count from the root. Automation and loading a project never move the
faders.

**Transpose from keys.** With **Transpose** on, play a note on the chosen channel and the melody moves so that
note's pitch becomes the root. It moves the nearer way, at most 5 semitones down or 6 up, so the melody stays
close to its range. The move stays after you let go, until you play another key, and it is saved with your
project. These transposing notes don't go on to the instrument. Notes on other channels (when **From channel**
isn't **Any**) still pass through.

### PATTERN

| Control | Range | What it does |
|---|---|---|
| **Length** | 2-64 sixteenths, default 16 | How long the pattern is before it repeats. 16 is one bar of 4/4, 12 is a bar of 3/4, 64 is four bars. Click to type a number, or drag up or down (hold **Shift** for finer steps). |

**NOW PLAYING** shows what Meloddity is doing:

- the note sounding now, with its MIDI note number and velocity ("stopped" when the transport is stopped, "rest"
  in a rest),
- the harmony note, if there is one,
- the **Tie** light (the note is held into the next one) and the **Rest** light,
- **Step** x / y: the sixteenth of the pattern playing now.

The pattern is locked to the song: it starts at the start of the song (bar 1) and repeats every **Length**
sixteenths from there. So if you start playback in the middle of the song, Meloddity plays what belongs at that
point, just as it would in a full play-through.

### RHYTHM

Each note gets a length from **Note value**, which **Variation** may change. Then it may become a rest (**Rest**)
or tie into the next note (**Legato**).

| Control | Range | What it does |
|---|---|---|
| **Note value** | 1/1, 1/2, 1/4, 1/8, 1/16, 1/32; default 1/16 | The base length of each note. |
| **Variation** | 100 % longer … Off … +100 % shorter; default Off | Left of the middle: some notes get longer. Right: some get shorter. In the middle it is off and every note has the base length. |
| **Legato** | 0-100 %, default 20 % | The chance a note ties into the next one. |
| **Rest** | 0-100 %, default 10 % | The chance a note becomes a rest. |
| **Triplets** | on/off, default off | Lets Variation pick triplet lengths (1/2, 1/4, 1/8 and 1/16 triplets). |
| **1/32** | on/off, default on | Lets Variation pick 1/32 notes. |
| **Realtime** | on/off, default off | New rhythm dice every time round the loop. |
| **Dice rhythm** | | New settings for the four rhythm knobs, and new rhythm dice. |

**Variation** moves notes along a ladder of lengths: 1/1, 1/2, 1/2 triplet, 1/4, 1/4 triplet, 1/8, 1/8 triplet,
1/16, 1/16 triplet, 1/32 (triplets and 1/32 only when they are switched on). It comes in gently: about 9 % of the
notes change at a quarter of the way, 27 % at half, 49 % at three quarters and 75 % at full, so even fully turned a
quarter of the notes keep the base length. The further you turn it, the more often a note jumps two or three rungs
(say from 1/8 to 1/32) instead of one. A note that would run past the end of the pattern is cut at the loop point.

**Legato** and ties: a legato note holds on until the next note starts, overlapping it a little so a mono synth
glides or plays it legato. If the next note has the same pitch, the two become one longer note (a tie). A legato
note before a rest holds for its full length. Notes without legato are let go a little early, so they sound
detached. Ties stop at the loop point: each loop starts a fresh note.

Each rhythm knob has an **LFO** square under it. It is filled when that knob's LFO is on and its Amount isn't 0 %.
While the song plays, a lighter pointer and a dot on the ring show where the LFO has moved the knob.

### VELOCITY & HARMONY

| Control | Range | What it does |
|---|---|---|
| **Velocity variation** | ±0 to ±64, default ±10 | A random spread around the base velocity, rolled for each note. |
| **Base velocity** | 1-127, default 100 | The velocity notes start from. Drag up or down; double-click for 100. |
| **Harmony** | 0-100 %, default 0 % | The chance that a note gets a second note above it. |
| **Intervals** | 3rd, 4th, 5th, 6th, Octave; default 3rd and 5th | Which intervals a harmony note can be. Click for a menu and tick or untick each one; one of the ticked intervals is picked at random each time. |

Harmony notes follow the key's scale: in C major a 3rd above E is G, a 3rd above D is F. (A melody note outside the
scale keeps its distance from the scale note below it.) A harmony note starts with its melody note, lasts as long,
and plays 8 velocity steps softer. If no interval is ticked, Harmony does nothing.

### LFOS

Each of the four LFOs moves one rhythm knob: **1** moves **Note value**, **2** **Variation**, **3** **Legato** and
**4** **Rest**. The LFOs are locked to the song position, so a passage plays the same way every time you play it.

| Control | Range | What it does |
|---|---|---|
| **On** | on/off, default off | Switches the LFO on. |
| Wave display | | Shows two cycles of the shape. While the song plays, a dot at the right shows the LFO's value now. |
| **Sync** / **Free** | default Sync | **Sync**: the rate is a note length or a number of bars at the song's tempo. **Free**: the rate is in Hz. |
| **Shape** | Sine, Triangle, Ramp up, Ramp down, Square, Random (S&H), Smooth random; default Sine | The wave. **Random (S&H)** jumps to a new random value each cycle; **Smooth random** glides between random values. |
| **Rate (sync)** | 1/16, 1/8, 1/4, 1/2, 1 bar, 2 bars, 4 bars, 8 bars, 16 bars; default 1 bar | How long one cycle lasts with **Sync**. Click for a menu. |
| **Rate (free)** | 0.01-20 Hz, default 0.50 Hz | Cycles per second with **Free**. Drag up or down (hold **Shift** for finer steps); double-click for the default. |
| **Amount** | −100 % to +100 %, default 0 % | How far the LFO moves its knob, either way, as a share of the knob's travel. A negative amount turns the wave upside down. For **Note value**, full amount moves it half its travel either way. |
| **Phase** | 0-359°, default 0° | Where in its cycle the LFO starts. |
| **Dice LFOs** | | New shape, rate, amount and phase for all four LFOs. **On** stays as it is. |

An LFO only changes something when it is **On** and its **Amount** isn't 0 %. A knob can never be pushed past its
ends: the LFO stops at the end of the knob's travel.

## Dice and Realtime

Meloddity's dice are fixed random numbers. The melody dice decide which note each step picks (and the harmony);
the rhythm dice decide the lengths, rests, ties and velocity variation; the LFO dice drive the two random LFO
shapes. With the same dice, the pattern plays the same way every loop. Moving a fader or a knob changes what that
same roll plays: raise a fader and some notes switch to it, turn up Rest and some notes drop out, and turning back
brings the same notes back.

The dice buttons do two things at once: they give the controls new, musical settings that you can see and tweak,
and they roll new dice.

| Button | Sets | Rolls new |
|---|---|---|
| **Dice melody** | The note faders: the root always fairly likely (60-100 %), most other notes of the scale somewhere between 15 and 100 % (some at 0 %), notes outside the scale mostly 0 % and otherwise low. The range: **Low** between C1 and C3, one to two and a half octaves wide, never above C6. | Melody dice |
| **Dice rhythm** | **Note value** (mostly 1/16 or 1/8, sometimes 1/4 or 1/32), **Variation** (off about a third of the time, otherwise up to 60 % either way), **Legato** (0-60 %), **Rest** (0-40 %). | Rhythm dice |
| **Dice LFOs** | Shape, Sync or Free (mostly Sync), rate (synced 1/4 to 8 bars, or 0.05-4 Hz), Amount (10-75 % either way) and Phase (in steps of 45°) for all four LFOs. | LFO dice |
| **Dice all** | All of the above. | All three |

The dice buttons don't touch the key, scale, length, harmony, velocity or the LFOs' On switches. The dice are saved
with your project, so the phrase comes back exactly when you reopen it.

**Realtime.** The melody and the rhythm each have a **Realtime** button. With it on, that half rolls new dice every
time the pattern goes round, so the melody (or the rhythm) never repeats exactly. The settings still shape it: the
faders still decide which notes are likely. Switch Realtime off and the pattern goes back to the saved dice. You
can mix them: a fixed rhythm with a Realtime melody gives the same groove with new notes every loop, and the other
way round.

## Drag MIDI

**Drag MIDI** turns what Meloddity plays into a MIDI clip you can drop on any track (full version only).

1. Choose the length in the menu next to it: 1, 2, 4, 8 or 16 bars.
2. Press on **Drag MIDI** and drag it onto a MIDI or instrument track in your DAW, then let go.

The clip holds exactly what Meloddity plays from the start of the song (bar 1) with the settings and dice as they
are now: the notes, lengths, ties, rests, velocities and harmony notes, with the LFOs and Realtime passes as they
would play, the transposition from **Transpose from keys** (if it is on) and the **Out ch** channel. The file
carries the song's tempo and a 4/4 time signature. Because the same dice give the same pattern, the clip matches
what you heard in a play-through from the start.

## Using Meloddity in your DAW

Meloddity plays while your DAW's transport runs, in time with the song, and is silent when it stops. It has no
sound of its own: its notes go to an instrument. Notes you play into it pass through (so you can play along),
unless **Transpose from keys** is on.

### Logic Pro (Mac)

Put Meloddity in a software instrument track's **MIDI FX** slot: **MIDI FX > Audio Units > alittlesound >
Meloddity**. The track's instrument plays its notes. Press play.

### Ableton Live

Use the VST3 version: Live doesn't load Audio Unit MIDI effects, so the AU won't appear there.

1. Load Meloddity (VST3) on a MIDI track.
2. On a track with your instrument, set **MIDI From** to that track, and in the box below it choose
    **Meloddity**.
3. Set the instrument track's monitoring to **In** (or arm it) if you don't hear anything, and press play.

Meloddity has an audio output only so that Live loads it; the output is always silent.

### Bitwig Studio, Reaper and others

Put Meloddity in front of an instrument on the same track: in Bitwig, before the instrument in the device chain;
in Reaper, first in the track's FX chain, with the instrument after it. Press play.

## MIDI

- **Notes out**: Meloddity's melody and harmony notes go out on the **Out ch** channel (1-16).
- **Notes in**: with **Transpose from keys** off, every note you play passes straight through. With it on, notes
  on the **From channel** channel (or on any channel, with **Any**) transpose the melody and go no further.
- **Everything else** (controllers, pitch bend, aftertouch and so on) passes straight through.
- **Stopping**: when the transport stops or jumps (a loop or a locate), Meloddity ends the notes it is playing, so
  nothing hangs.
- **Automation**: every control on the panel is a plug-in parameter, so your DAW can automate it (the faders, the
  range, key, scale, transpose, rhythm, Realtime, velocity, harmony and its intervals, length, out channel and
  every LFO setting). Choosing a scale by automation doesn't move the faders; choosing it on the panel does.

Meloddity has no MIDI learn and no preset menu: save settings you like with your DAW's own preset or channel-strip
saving.

## Tips

- **Bass lines**: set **Low** and **High** an octave apart in the bass, raise the root and fifth faders, set
  **Note value** to 1/8 and **Legato** to 40-60 % for a mono synth that slides.
- **Hooks**: a short **Length** (6, 8 or 12 sixteenths) against a 16-step bar makes a phrase that shifts against
  the beat.
- **Keep the groove, change the notes**: leave the rhythm fixed and turn on the melody's **Realtime**.
- **Follow the chords**: turn **Transpose** on and play (or record) the roots of your chord changes into
  Meloddity; the melody moves with each chord.
- **Slow movement**: put LFO 4 (Rest) on a synced 4- or 8-bar sine with 30-50 % Amount so the line thins out and
  fills in over a section.
- **Found a great roll?** Drag it out with **Drag MIDI** before you press a dice button: Meloddity has no undo of
  its own, and new dice replace the old ones.

## Troubleshooting

**I don't hear anything.**
Meloddity only plays while the transport runs. Check that its notes reach an instrument (see
[Using Meloddity in your DAW](#using-meloddity-in-your-daw)) and that at least one note fader inside the
**Low**-**High** range is above 0 %. A very high **Rest** also makes it go quiet.

**The melody is in the wrong key.**
Set **Key** and **Scale** in the KEY section. If **Transpose** is on, check **Transposed by**: the last key you
played moved the melody.

**Notes I play don't reach the instrument.**
**Transpose from keys** is on, so those notes transpose the melody instead. Turn it off, or set **From channel** to
one channel and play along on another.

**The melody goes silent for a moment every 30 seconds.**
That is demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

**Drag MIDI opens the licence panel.**
Drag MIDI is part of the full version. Enter your licence key.

**Meloddity doesn't appear in Ableton Live on the Mac.**
Live doesn't load Audio Unit MIDI effects: use the VST3 version, and check that Live's VST3 plug-in folder is
switched on in its settings.

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/meloddity/manual/>, with a PDF to
download.

For help with Meloddity, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Meloddity is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it
means you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Meloddity uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Meloddity is an independent project: the way its faders, rhythm knobs and dice work was
inspired by a Eurorack stochastic sequencer module, and it contains no code, text or panel design from it and is not
affiliated with or endorsed by its maker.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
