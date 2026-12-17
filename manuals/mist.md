# Mist 1.1.1

*User manual · alittlesound studios*

![The Mist editor](images/Mist.png)

Mist is a texture effect. It keeps recording what you play into it, then plays that recording back as clouds of
grains, slow stretched smears, pitch-shifted loops or shifting spectral washes. Freeze holds the recording so you can
play with it for as long as you like. Mist is an independent project, inspired by an open-source Eurorack texture
module, with twelve LFOs and MIDI added for use in your DAW.

## At a glance

- **Audio effect**, stereo in and out (a mono input feeds both sides). VST3, Audio Unit and CLAP on the Mac; VST3
  and CLAP on Windows.
- **Four modes:** Granular, Stretch, Looping Delay and Spectral.
- **Four buffer qualities**, from clean stereo (1 second) to grainy mono (8 seconds).
- **FREEZE** holds the buffer; **TRIG** fires a grain, taps a delay time or adds a spectral glitch.
- Nine sound knobs, each with its own **ATTEN** knob setting how far the LFOs move it.
- **Twelve LFOs** with five shapes, free, tempo-synced and audio-rate modes, and Pitch Follow.
- **MIDI:** notes can set the note Pitch Follow follows, and can fire TRIG.
- Randomize buttons for the knobs, the mode and the LFOs.

## Installing

Mist runs on:

- **macOS 11 or later** (Apple Silicon and Intel): VST3, Audio Unit and CLAP.
- **Windows 10 or 11, 64-bit**: VST3 and CLAP.

### Mac

1. Download `Mist-mac-signed.zip` and unzip it. The Mac version is signed and notarized by Apple, so macOS opens
    it without warnings.
2. In the Finder, choose **Go > Go to Folder…**, type `~/Library/Audio/Plug-Ins` and copy each file into its
    folder:

    | File | Folder | Used by |
    |---|---|---|
    | `Mist.component` | `Components` | Logic Pro, GarageBand, MainStage |
    | `Mist.vst3` | `VST3` | Ableton Live, Bitwig Studio, Cubase, Reaper and others |
    | `Mist.clap` | `CLAP` | Bitwig Studio, Reaper and others |

    Create a folder if it isn't there.

3. Open your DAW and let it scan for new plug-ins. In Logic Pro, if Mist doesn't appear, open
    **Settings > Plug-in Manager**, select it and click **Reset & Rescan Selection**.

### Windows

1. Download `Mist-windows.zip`. Before you unzip it, right-click it, choose **Properties** and, if there's an
    **Unblock** box at the bottom, tick it and click **OK**.
2. Unzip it and copy the files into the standard plug-in folders:

    | File | Folder |
    |---|---|
    | `Mist.vst3` | `C:\Program Files\Common Files\VST3` |
    | `Mist.clap` | `C:\Program Files\Common Files\CLAP` |

    `Mist.vst3` is a folder: copy the whole folder. Create the `CLAP` folder if it isn't there.

3. Open your DAW and rescan your plug-ins.

The Windows version isn't code-signed yet. Your DAW loads it normally. If Windows SmartScreen warns about the
download, choose **More info > Keep** (or **Run anyway**).

Mist is an audio effect: load it on an audio track, a bus or a return/send.

## Licence key and demo mode

Mist is paid software. Until you enter a licence key it runs as a **demo**: everything works, but a **DEMO**
badge shows next to the **ALITTLESOUND** name at the top left of the editor, and the sound goes quiet for 2 seconds
every 30 seconds, with short fades so it doesn't click.

### Entering your key

1. Buy Mist on the alittlesound website. Your licence key comes by email after checkout (from Polar, the shop
    that handles the payment), and it is also in your Polar account.
2. In the editor, click the **ALITTLESOUND** name at the top left. The licence panel opens.
3. Click the key box, paste or type your key and press **Return** (or click **Activate**).
4. Mist checks the key online once. When it says **Licensed on this computer.**, the DEMO badge goes away and
    the demo limits end, in every copy of Mist in your projects.

After that, Mist works offline on that computer: it doesn't go online again.

### Moving to another computer

Your key activates a limited number of computers. To move Mist to a new one, open the licence panel on the old
computer and click **Deactivate this computer**, then enter the key on the new one. If the old computer is gone,
deactivate it in your Polar account. Copying the licence file to another computer doesn't work: each computer needs
its own activation.

### If the key isn't accepted

| Message | What to do |
|---|---|
| Couldn't reach the licence server. | Check your internet connection and try again. The key only needs the internet once. |
| That key wasn't recognised. | Check for missing or extra characters. Copy and paste it rather than typing. |
| That key isn't for this plug-in, or it's no longer valid. | Each plug-in has its own key. Check you're using the Mist key. |
| This key can't be activated on another computer. | It's in use on as many computers as it allows. Deactivate one (above) and try again. |
| The licence server is busy. | Wait a minute and try again. |

## Quick start

1. Put Mist on a track with something sustained or melodic on it: a pad, a guitar loop, a vocal.
2. Press play. With the default settings you hear the dry sound mixed 50/50 with a cloud of grains.
3. Turn **DRY / WET** up to about 80 % to hear more of the cloud.
4. Turn **SIZE** and **DENSITY** to change the grains: longer and slower, or short and busy. Turn **POSITION** up to
    reach further back into the last second of audio.
5. Click **FREEZE**. Mist stops recording and keeps playing from what it holds. Stop the music: the texture carries
    on. Move **POSITION** and **PITCH** to explore the frozen sound.
6. Try the other modes: **Stretch** for slow smears, **Looping Delay** for pitch-shifted echoes and loops,
    **Spectral** for washes and drones.
7. Open the **LFOs** drawer, set **LFO 1** to **Position**, then turn the **ATTEN** knob next to **POSITION** to the
    right. The grains now wander through the buffer on their own.

## The panel

### Top bar

| Control | What it does |
|---|---|
| **ALITTLESOUND** | Opens the licence panel. **DEMO** shows next to it until you enter a key. |
| **WINDOW** 75% / 100% / 150% / 200% | The size of the editor. 100% is 1200 points wide. Mist remembers the size in your project. |
| **Randomize all** | New random settings for the nine sound knobs, the mode, all nine ATTEN knobs and all twelve LFOs (see [Randomizing](#randomizing)). |

### The nine sound knobs

Each card has a big knob, its value underneath, and a small **ATTEN** knob (an attenuverter) on the right. The
ATTEN knob sets how far, and which way, the LFOs aimed at that knob move it. It does nothing until an LFO is aimed
there. The small line under each name (for example "grain start") is a reminder of the knob's main job in Granular
mode; in the other modes some knobs do something else (see [The four modes](#the-four-modes)).

| Control | Range | Default | What it does |
|---|---|---|---|
| **POSITION** | 0–100 % | 30 % | Where in the recording the sound is played from. Higher reaches further back in time. |
| **SIZE** | 0–100 % | 60 % | Grain length in Granular mode; its job changes with the mode. |
| **PITCH** | −24 to +24 st | 0 st | Transposition, in semitones. The knob has flat spots on musical intervals, so it's easy to land on an octave, a fifth and so on. |
| **DENSITY** | 0–100 % | 75 % | In Granular mode: how many grains. Noon is none; left of noon gives steady, regular grains, right of noon random ones. More grains the further you turn either way. Its job changes in the other modes. |
| **REVERB** | 0–100 % | 30 % | Amount and length of the reverb on the effect sound. |
| **TEXTURE** | 0–100 % | 55 % | In Granular mode: the grain shape, then a smear. Its job changes with the mode. |
| **DRY / WET** | 0–100 % | 50 % | The mix of your dry signal and Mist's sound. The last couple of percent at each end are fully dry and fully wet. Fully dry is the same level as the input. |
| **SPREAD** | 0–100 % | 40 % | Stereo width: each grain gets a random place in the stereo field. Used in Granular mode only. |
| **FEEDBACK** | 0–100 % | 25 % | Sends Mist's output (before the reverb) back into its input, for repeats and build-up. A filter keeps low rumble from building up. High settings can run away: bring it down if the sound keeps growing. |

| ATTEN knob | Range | Default | What it does |
|---|---|---|---|
| **− ATTEN +** (one per sound knob) | −100 to +100 % | 0 % | How far the LFOs move that knob. Right of noon moves it the LFO's way, left of noon turns the LFO upside down. It's gentle near the centre and strong towards the ends: at 50 % the LFOs move the knob a quarter as far as at 100 %. For **PITCH** it's gentler still near the centre, for fine vibrato, and reaches ±48 semitones at the ends. |

Under a knob that LFOs are aimed at, a small **LFO** tag shows numbered squares, one per LFO:

- **Filled:** that LFO is moving the knob.
- **Outlined:** the ATTEN knob is at 0, so the LFO has no effect yet.
- **Grey:** the LFOs for that knob are switched off in the LFO bar.

While audio runs, a light dot rides the ring of each modulated knob, showing where the LFOs push it right now, over
a faint band showing how far they can reach.

### INPUT, ROOT, PITCH FROM and TRIG FROM

| Control | Range | Default | What it does |
|---|---|---|---|
| **INPUT** | Off, −59.9 to +18 dB | 0.0 dB | Level into Mist (and into its recording). Fully left is **Off**. Turn it up for quiet sources, down if a loud source distorts. It changes the dry part of the DRY / WET mix too. |
| **ROOT** | C0–C5 | C3 | The note that audio-rate LFOs with **PITCH FOLLOW** follow, until a MIDI note arrives. Once a note arrives, the readout shows that note with a green **MIDI** tag. (Mist calls MIDI note 60 C3.) |
| **PITCH FROM** | Any channel, Channel 1–16 | Any channel | MIDI notes on this channel set the note Pitch Follow follows. |
| **TRIG FROM** | Off, Any channel, Channel 1–16 | Off | MIDI notes on this channel fire **TRIG**. |

ROOT and the MIDI notes don't transpose Mist's sound: use **PITCH** for that. They only set the speed of LFOs in
Audio mode with Pitch Follow on (see [The LFOs](#the-lfos)).

### MODE, QUALITY, FREEZE and TRIG

| Control | What it does |
|---|---|
| **MODE**: Granular / Stretch / Looping Delay / Spectral | How Mist plays back its recording (see [The four modes](#the-four-modes)). |
| Dice button (above the last mode button) | New random settings for the nine sound knobs and the mode. |
| **QUALITY · BUFFER LENGTH** | How the recording is stored, and how long it is (see [Buffer quality](#buffer-quality)). |
| **FREEZE** | Click to hold the recording; it turns red. Click again to let go. |
| **TRIG** | A tap: fires a grain (Granular), restarts the stretch (Stretch), taps the delay time (Looping Delay) or adds a glitch (Spectral). |

FREEZE and TRIG show **LFO** tags too when LFOs are aimed at them.

### The LFO bar

| Control | What it does |
|---|---|
| **LFOs** | Opens or closes the drawer with the twelve LFOs. The window grows to make room. Mist remembers whether it's open. |
| The names in the bar | One for each control that LFOs are aimed at, with its LFO numbers. Click a name to switch all the LFOs aimed at that control off; their settings stay. Click again to switch them back on. A switched-off name is grey and crossed out. The bar also shows how many of the twelve LFOs are in use. |
| **Randomize LFOs** | New random settings for all twelve LFOs. |

### Using the controls

- **Knobs:** drag up or down. Hold **Shift** while dragging for finer steps. The mouse wheel works too.
- **Double-click** a knob to put it back to its default.
- Hold the mouse over a control for a short tooltip.
- Every control can be automated in your DAW. The LFO settings show up as "LFO 1 Speed", "LFO 1 Amount" and so on,
  and the bar's switches as "LFOs to Position" and so on.

## The four modes

Mist records its input all the time (except in Spectral mode, which works on the incoming sound directly, and while
frozen). The mode decides how it plays that recording back. **REVERB**, **DRY / WET** and **FEEDBACK** work the same
in every mode; **SPREAD** only works in Granular mode.

Switching between Granular, Stretch and Looping Delay keeps the recording. Switching into or out of Spectral empties
it and lets go of FREEZE.

### Granular

Short slices of the recording ("grains") are played, overlapped and spread across the stereo field.

| Knob | In Granular mode |
|---|---|
| **POSITION** | Where in the recording each grain starts. Low is the most recent audio, high is further back. |
| **SIZE** | Grain length: short clicks to long, smooth pieces. |
| **PITCH** | Transposes each grain. |
| **DENSITY** | Grain rate. Noon: no grains. Left of noon: steady, regular grains, more as you turn left. Right of noon: grains at random moments, more as you turn right. |
| **TEXTURE** | Grain shape. Fully left the grains are hard-edged boxes, then triangles, then smooth bells at about 75 %. Above 75 % a smear (diffusion) is added. |
| **SPREAD** | How far each grain is panned at random. |
| **TRIG** | Fires one extra grain. With DENSITY at noon you can play grains one at a time, by hand, from an LFO or from MIDI notes. |

### Stretch

The recording is played back stretched in time, without the speed changing the pitch. Good for slow, smooth smears.

| Knob | In Stretch mode |
|---|---|
| **POSITION** | Where in the recording playback reads from. |
| **SIZE** | The size of the stretching window: small sounds grainier, large smoother. |
| **PITCH** | Transposes the sound without changing its speed. |
| **DENSITY** | Smear (diffusion): more blurs the sound. |
| **TEXTURE** | A filter. Noon is open. Left of noon a low-pass filter closes, making it darker; right of noon a high-pass filter opens, making it thinner. |
| **TRIG** | Playback jumps to the far end of the buffer, then slides back to where POSITION is set, taking as long as the gap since the previous trigger. |

### Looping Delay

A delay with a pitch shifter. Frozen, it becomes a looper.

| Knob | Not frozen | Frozen |
|---|---|---|
| **POSITION** | Delay time, up to the buffer length. | Where the loop starts. |
| **SIZE** | The pitch shifter's window size. | Loop length, from very short to the whole buffer. |
| **PITCH** | Pitch shift of the delayed sound. | Loop playback speed: pitch and speed change together, like a tape. |
| **DENSITY** | Smear (diffusion). | Smear (diffusion). |
| **TEXTURE** | A filter, as in Stretch mode. | A filter, as in Stretch mode. |

**TRIG** taps the delay time: the time between two taps becomes the delay time, and while frozen the loop length
(PITCH then shifts the pitch without changing the speed). A tap also restarts the loop. The tapped time holds while
the taps keep coming within the buffer length (1 second at Stereo 1 s); after that Mist goes back to POSITION and
SIZE. To lock the delay to your song's tempo, aim a synced LFO at **Trigger** (see [Tips](#tips)).

### Spectral

Mist splits the sound into its frequencies and rebuilds it. It works on the incoming sound, keeping a set of
spectral snapshots rather than a recording.

| Knob | In Spectral mode |
|---|---|
| **POSITION** | Which of the stored spectral snapshots is updated and played; turning it blends between them. |
| **SIZE** | Warps the spectrum. Noon is unchanged; either side bends the frequencies in a different direction. |
| **PITCH** | Shifts the whole spectrum up or down. |
| **DENSITY** | How the spectrum follows the input. Left of noon only some frequencies, picked at random, are updated, fewer the further left you go, so the sound flickers and lags behind. From noon to about 75 % it follows the input closely. Above that the new sound piles up on the old, for long smears. Away from noon the phases are also randomised, for a washier sound. |
| **TEXTURE** | Left of noon: the spectrum is quantised in steps, harshest fully left. Right of noon: loud and quiet parts are evened out, for a noisier, airier sound. Noon leaves it alone. |
| **FREEZE** | Holds the current spectrum: an instant drone. |
| **TRIG** | Adds a glitch while it's held (a tap holds it for 150 ms). Each time, Mist picks one of four glitches: smeared trails, a shift up with aliasing, a boosted partial, or a harsh high-pass. |

## FREEZE and TRIG

**FREEZE** stops Mist recording. Whatever is in the buffer stays there, and the mode keeps playing from it, so you
can stop the music and keep shaping the frozen sound. While frozen, **FEEDBACK** stops feeding back (nothing new is
recorded) and adds to the reverb instead, so higher Feedback gives a longer, washier tail.

FREEZE turns itself off when you change **QUALITY**, or switch into or out of **Spectral**, because those empty the
buffer.

**TRIG** works like a short press on a trigger button: each click opens it for 150 ms. What it does depends on the
mode (see above). You can also fire TRIG from an LFO (aim it at **Trigger**) or from MIDI notes (**TRIG FROM**).

FREEZE and TRIG aren't saved with your project, and neither is the recording: when you open a project, Mist starts
with an empty buffer and FREEZE off.

## Buffer quality

| Quality | Buffer | Sound |
|---|---|---|
| **Stereo 1 s** | 1 second, stereo | Clean. The default. |
| **Mono 2 s** | 2 seconds, mono | Clean, twice as long. Left and right are mixed to one. |
| **Stereo lo-fi 4 s** | 4 seconds, stereo | Lower sample rate and 8-bit storage: darker and grittier. |
| **Mono lo-fi 8 s** | 8 seconds, mono | The longest buffer, lo-fi and mono. |

The buffer length sets how far back **POSITION** can reach, the longest delay in Looping Delay mode and the longest
loop. Changing the quality empties the buffer and lets go of FREEZE. In the mono qualities, Granular mode can still
place grains across the stereo field with **SPREAD**.

## The LFOs

Click **LFOs** in the bar under the panel to open the drawer. There are twelve LFOs, each with the same controls.

| Control | Range | Default | What it does |
|---|---|---|---|
| Dice button | | | New random settings for this LFO. |
| Destination | None, Position, Size, Pitch, Density, Texture, Dry / Wet, Spread, Feedback, Reverb, Freeze, Trigger | None | What the LFO moves. |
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
- **AUDIO** runs fast enough to roughen and buzz the sound. Mist works its LFOs out 1,000 times a second, as the
  original module read its controls, so audio rates give a stepped, gritty modulation rather than clean FM.
- **PITCH FOLLOW** follows the last MIDI note on the **PITCH FROM** channel, or the **ROOT** knob until a note arrives.
  The note stays until the next one; note-offs don't change it.
- While audio runs, a dot rides the chosen shape button to show where the LFO is in its cycle (not in AUDIO mode,
  which is too fast to follow).

**Stacking.** Several LFOs can be aimed at the same destination: they add up. Their total then goes through that
knob's **ATTEN** knob. An LFO aimed at one of the nine sound knobs does nothing while that knob's ATTEN is at 0.

**Freeze and Trigger** have no ATTEN knob:

- An LFO aimed at **Freeze** holds the buffer while its wave is high ("on while the wave is high"). FREEZE is on
  while the button is on or the LFOs say so.
- An LFO aimed at **Trigger** fires TRIG each time its wave rises above the middle ("fires each time it rises").

With several LFOs on Freeze or Trigger, it's their total that counts. A square wave gives the clearest on and off.

The LFOs can't modulate each other.

## Randomizing

| Button | What it changes |
|---|---|
| **Randomize all** (top bar) | The nine sound knobs, the mode, the nine ATTEN knobs and all twelve LFOs. |
| Dice by **MODE** | The nine sound knobs and the mode. |
| **Randomize LFOs** (LFO bar) | All twelve LFOs. |
| Dice on an LFO | That LFO. |

The random settings are kept musical: **PITCH** stays at 0 st half the time, **DRY / WET** stays at 40 % or more,
**FEEDBACK** and **REVERB** stay at 70 % or less, and the LFOs are mostly slow (audio rate about one time in six).
**Randomize all** keeps the ATTEN knobs moderate (Pitch's the most) so the new LFOs are heard. Nothing randomizes
**QUALITY**, **INPUT**, **ROOT**, the MIDI channels or FREEZE.

Randomizing changes your settings straight away. If you like what you have, save it as a preset in your DAW first.
Mist has no preset browser of its own.

## Using Mist in your DAW

### Insert or send

- **On an insert** (directly on a track), use **DRY / WET** to set the mix.
- **On a send / return or aux bus**, set **DRY / WET** fully right, so the return carries only Mist's sound and your
  DAW's send level sets the mix.
- Mist delays the sound by about 2.5 ms and tells your DAW, which lines the track up with the others.

### Sending MIDI to Mist

Mist works as a plain audio effect. MIDI is only needed for Pitch Follow and for firing TRIG from notes.

- **Logic Pro, as a plain effect:** put Mist in an Audio FX slot (**Audio Units > alittlesound > Mist**).
- **Logic Pro, with MIDI:** make a software instrument track and choose Mist in its Instrument slot
  (**AU MIDI-controlled Effects > alittlesound > Mist**). Choose the audio to process in the **Side Chain** menu at
  the top of the Mist window. Notes on that track then reach Mist.
- **Ableton Live:** use the VST3 version (Live sends no MIDI to Audio Unit effects). Put Mist on an audio track. On a
  MIDI track, set **MIDI To** to that audio track, then to Mist, and arm the MIDI track or set its **Monitor** to
  **In**.
- **Bitwig Studio and Reaper:** notes on the same track reach Mist.

## MIDI

Mist listens to MIDI notes only; it doesn't respond to MIDI CCs, and it has no MIDI learn. You can still control
any of its settings from a controller with your DAW's own automation or controller mapping.

| What | Set with | What it does |
|---|---|---|
| Pitch Follow note | **PITCH FROM** (default: Any channel) | Each note-on sets the note that LFOs with PITCH FOLLOW follow. The last note stays until the next one. |
| TRIG | **TRIG FROM** (default: Off) | Each note-on fires TRIG, placed where the note falls in the audio. |

Note-offs and velocity are ignored. Use different channels for PITCH FROM and TRIG FROM to keep pitches and triggers
apart; with both on Any channel, every note does both.

## Tips

- **Endless pad from anything:** play a chord, click **FREEZE**, then stop. Use Granular mode with DENSITY a little
  right of noon, SIZE high and TEXTURE around 75 %, and let a slow LFO move POSITION.
- **Tempo-locked looping delay:** in Looping Delay mode, aim an LFO set to **SYNC**, Square, at **Trigger** (1/4 or
  1/8 works well; keep it shorter than the buffer). Each rise taps the delay time, so the echoes and the frozen loop
  follow the song's tempo.
- **Grains on the beat:** in Granular mode, set DENSITY to noon and aim a synced Square LFO at **Trigger**, or set
  **TRIG FROM** and play grains from a MIDI clip.
- **Reverse-ish swells:** in Stretch mode, aim a slow Saw LFO at Position with a negative ATTEN.
- **Gentle chorus:** a slow Sine LFO on Pitch with the Pitch ATTEN at about +15 % gives a slight wobble; for more
  shimmer, set PITCH to +12 st and DRY / WET around 30 %.
- **Spectral drone:** in Spectral mode, freeze a held note, then slowly turn SIZE and TEXTURE.
- **Lo-fi longer buffers:** switch to **Mono lo-fi 8 s** to reach a lot further back with POSITION, with a darker,
  grittier sound.

## Troubleshooting

**Mist is silent for a moment after I change the quality or switch to Spectral.**
Both empty the buffer, so there is nothing to play until new audio has been recorded. They also turn FREEZE off.

**FREEZE turned itself off.**
Changing QUALITY, or switching into or out of Spectral, empties the buffer and lets go of FREEZE.

**FREEZE and my frozen sound are gone when I reopen the project.**
The recording isn't saved with the project, so Mist always starts with an empty buffer and FREEZE off.

**SPREAD does nothing.**
It works in Granular mode only.

**An LFO isn't moving its knob.**
Check its number square under the knob. Outlined means that knob's ATTEN is at 0: turn it away from noon. Grey
means the LFOs for that knob are switched off in the LFO bar: click the name to switch them on. Also check the LFO's
AMOUNT isn't at 0 %.

**MIDI notes don't change the pitch.**
MIDI notes only set the note that audio-rate LFOs with PITCH FOLLOW follow, and can fire TRIG. Use the PITCH knob to
transpose.

**Mist doesn't get MIDI in Ableton Live.**
Use the VST3 version, and route a MIDI track to it with **MIDI To** (see
[Sending MIDI to Mist](#sending-midi-to-mist)).

**The sound keeps getting louder and messier.**
FEEDBACK is too high. Turn it down, or lower INPUT.

**The tapped delay time keeps going back.**
In Looping Delay mode, the time between taps holds only while new taps keep coming within the buffer length. Use an
LFO or MIDI notes on Trigger to keep it locked.

**The sound drops out for 2 seconds every 30 seconds.**
Mist is in demo mode. Enter your licence key (see [Licence key and demo mode](#licence-key-and-demo-mode)).

## Help and support

This manual is also on the website, at <https://alittlesoundstudios.com/plugins/mist/manual/>, with a PDF to
download.

For help with Mist, your licence key or your download, email <info@alittlesoundstudios.com>. News, updates and
the other alittlesound plug-ins are at <https://alittlesoundstudios.com>.

## Copyright and licences

Mist is Copyright © 2026 alittlesound studios LLC. All rights reserved. It is licensed, not sold: using it means
you accept the end user licence agreement that comes with it (`LICENSE` in the download).

Mist uses open-source components, which keep their own licences; they are listed, with their licence texts, in
`NOTICE.md` in the download. Mist is an independent project, inspired by an open-source Eurorack texture module, and
is not made, approved or supported by the module's makers.

VST is a trademark of Steinberg Media Technologies GmbH. Audio Units is a trademark of Apple Inc.
