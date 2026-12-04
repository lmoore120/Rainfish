<p align="center">
  <img src="files/assets/rainfish_splash.png" alt="Rainfish - Open-Source Software for Animal Color Change Videos" width="640">
</p>

# Rainfish

**Open-source software for measuring animal color change from video.**

<!-- After the repository is on GitHub, replace OWNER/REPO below to show the test status. -->
<!-- [![tests](https://github.com/OWNER/REPO/actions/workflows/tests.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/tests.yml) -->

Rainfish turns videos of an animal changing color into numbers: how fast it
changed (the rate) and how far (the capacity). It takes you from raw videos
to results in one window, checking each step before the next one unlocks.

**Most of the work is automatic.** On every frame, Rainfish finds by
itself:

- **the animal** and its outline, against the background
- **the landmarks** around that outline (all 43 for the built-in killifish
  scheme)
- **the color standard**, located from the colors and layout of its patches
- **the scale bar**, or, if there isn't one, the scale from the color
  standard's squares
- **the lightbox edge**, if one is in view, and the background color

You type each video's **label** once, on its first frame, and Rainfish fills
it in on all the others. Otherwise you only step in for minor adjustments:
dragging a point that's slightly off, or clicking the color standard or
scale bar on the occasional frame where they couldn't be found. For animals
other than killifish, you place the primary landmarks yourself (or drop in
your animal's default shape and adjust it), and Rainfish fills in the rest.

1. **Videos**: put the videos in a project folder.
2. **Extract frames**: pull the sharpest frame at each of a set of evenly
   spaced times in each video, recording each frame's true time, plus an
   optional extra frame at a time you choose (for example, the end of a
   trial).
3. **Review**: look over each video's frames and drop or replace bad ones.
4. **Landmark**: check each frame's automatically placed outline, color
   standard and scale, adjust anything that's off, and accept it. The
   color standard, scale bar and label can each be switched off.
5. **Checks**: facing direction, landmark quality, color standard and scale.
6. **Extract color**: warp every frame onto a common shape and sample color
   with [Colormesh](https://CRAN.R-project.org/package=Colormesh), calibrated
   against a color standard in shot, then convert to CIE L\*a\*b\*.
7. **Results**: rate and capacity of change for every video, with graphs and
   color maps.

## Statement of need

Many animals change color over seconds to hours, and measuring that change
from video by hand means landmarking hundreds of frames, calibrating each
one against a color standard, and fitting curves, typically across several
separate tools and scripts. Rainfish brings these steps together in one
place for researchers studying color change in fish and other animals,
keeps every intermediate file in a project folder, and checks each step's
input before it runs, so a step can't quietly run on missing or
half-finished data.

It works for any animal with a recognizable outline. The 43-landmark
killifish scheme is built in, and **Create your own...** lets you define
the primary landmarks, the number of semilandmarks between them, and a
default shape from one of your own frames.

## Experimental setup

Rainfish measures color from what the camera records, so how you film
matters as much as the software. Each video should show **one animal**,
filmed **from the side**, against an **even background**, with a **color
standard** and a **scale bar** in shot.

<p align="center">
  <img src="docs/images/example_frame_labeled.jpg" alt="Example frame: a killifish in a narrow tank on a lightbox, with a color standard, millimeter scale and ID label in view" width="380">
  <br>
  <em>An example frame (killifish ECKO_o4b5), with each part of the setup labeled.
  The unlabeled frame is <a href="docs/images/example_frame.jpg">here</a>.</em>
</p>

### What to have in every video

| | What | Why it's needed | Notes |
|---|---|---|---|
| 1 | **Color standard** | Every frame is calibrated against it, so color can be compared across videos, lighting and cameras. | Rainfish uses 6 patches: white, light grey, mid grey, red, green and blue. Their known values are in `files/RGB_calib_val.csv`; if you use a different card, replace those values with your card's. Keep the card in the same plane as the animal and out of glare. It can be switched off on the Steps tab, but step 6 can't calibrate frames without it. |
| 2 | **Scale bar** | Converts pixels to millimeters, so size and distance are real-world. | Any ruler or bar of known length; enter its length in Settings (default 11.5 mm). Rainfish looks for it automatically, or you can click its two ends (S). If there's no scale bar, the width of the color standard's squares is used instead. Can be switched off. |
| 3 | **Label** | Identifies the animal in the results. | A printed card with the animal's ID, typed in once per video while landmarking (T). Any labeling system works; the ID is whatever you type. Can be switched off if your file names already identify each animal. |
| 4 | **The animal, side view** | Landmarks are placed around the animal's outline, and every frame is warped onto one common shape before color is sampled. | One animal per video, lying flat to the camera (a narrow tank helps), not touching the edges of the frame. Frames where it turns toward the camera can be skipped (X) while landmarking. |
| 5 | **Even background** | The animal is found as the shape that differs from the background, and the background color is recorded beside every frame. | A lightbox works well. White or black; set which in Settings. If a round lightbox edge is in view, Rainfish detects it and ignores everything outside it. |

### Camera and video

- **File types:** `.mp4`, `.mov`, `.avi`, `.mkv`, `.m4v`, `.wmv`, `.mpg` and
  `.mpeg`. Phone, GoPro and most lab cameras record in one of these.
- **Phone videos (HEVC / H.265):** recent iPhones and some GoPros record in
  HEVC, which OpenCV can decode slightly soft or color-shifted. Tick
  **Decode frames with ffmpeg** under step 2 for these (it needs
  [ffmpeg](https://ffmpeg.org) installed; on Windows, `winget install ffmpeg`).
  To check a video, right-click it in Windows and choose
  **Properties → Details**, or open it in VLC and choose
  **Tools → Codec Information**.
- **Keep the camera and lighting fixed** for the whole video. If your camera
  allows it, **lock exposure, focus and white balance**: automatic
  adjustments change the recorded color mid-video. The color standard
  corrects for much of this, but not all.
- **Length:** at least as long as the time window set in Settings (120 s by
  default), plus the optional extra frame if you use one. Rates need at
  least **4 frames per video**; 10 is typical.
- **Recording time:** read from inside the file for `.mov` and `.mp4` from
  phones and GoPros. For other formats Rainfish uses the file's modified
  date and warns you, since that may be when the file was copied.
- **Resolution:** anything where the animal spans a few hundred pixels or
  more. Larger is better for landmarking and color sampling.

## Animals Rainfish could work on

Rainfish was developed and tested on **killifish**, which has the built-in
43-landmark scheme and automatic landmark detection. For other animals you
make a profile with **Create your own...** and place the primary landmarks
yourself (or drop in your default shape with G and adjust it).

It suits animals that **change color over seconds to hours**, have a
**recognizable outline from the side**, and can be **filmed one at a time
in a small arena**. For example:

- **Other fish:** zebrafish, medaka, guppies, sticklebacks, cichlids,
  gobies, flatfish (filmed from above, as they lie)
- **Amphibians:** tree frogs and tadpoles
- **Reptiles:** chameleons, anoles and other lizards
- **Crustaceans:** shrimp, prawns and crabs, such as fiddler crabs, which
  change color over the day
- **Insects and spiders:** stick insects, some beetles, and crab spiders

**Harder cases:** animals whose outline changes shape a lot as they move,
such as octopus, cuttlefish and squid, don't map well onto a fixed set of
landmarks, and very fast changes (well under a second) need frames closer
together than Rainfish's usual spacing. Patterned or partly transparent
animals work, but outlines may need more correction by hand.

## Installation

Rainfish needs **Python 3.10 or newer** and, for steps 6 and 7, **R 4.x**.

1. Download or clone this repository.
2. Install the Python packages:

   ```bash
   python -m pip install -r requirements.txt
   ```

   Tkinter, which draws the window, comes with Python on Windows and macOS.
   On Linux, install it with your package manager (for example
   `sudo apt install python3-tk`).
3. Install [R](https://cran.r-project.org/), then in R:

   ```r
   install.packages(c("Colormesh", "geomorph", "Morpho", "imager", "dplyr", "abind"))
   ```

   Steps 1 to 5 work without R.
4. Optional: install [ffmpeg](https://ffmpeg.org) to decode phone videos
   in HEVC / H.265 (see [Camera and video](#camera-and-video)). On Windows:

   ```bash
   winget install ffmpeg
   ```

## Getting started

```bash
cd files
python rainfish_gui.py
```

1. **New...** creates a project folder with its subfolders.
2. Copy your videos into the project's `videos` folder.
3. On the **Settings** tab, set the frames per video (at least 4; 10 is
   typical), the scale bar length and the background.
4. On the **Steps** tab, choose your animal and which extras every frame
   needs, then work down steps 1 to 7.

Everything is saved in the project folder: frames, landmarks, color data
and results. Rainfish never edits its own R scripts. It writes configured
copies into `<project>/_generated/` and runs those.

### Example videos

No videos of your own yet? Five example videos of killifish
(*Anablepsoides hartii*), filmed with the setup shown in
[Experimental setup](#experimental-setup), can be downloaded from
**[this Google Drive folder](https://drive.google.com/drive/folders/1X7jpOkLXA6LipNReIr0qypzBhzKc5Op8?usp=sharing)**. The link and
these instructions are also in [example_videos.txt](example_videos.txt).

1. Download the videos.
2. In Rainfish, click **New...** to make a project folder, and copy the
   videos into its `videos` folder.
3. Leave the Animal set to **Fish (killifish, 43 landmarks)** and work
   through steps 1 to 7.

They're a good way to try Rainfish, or to check that everything is
installed and working, before filming your own animals.

### Your own animal

Choose **Create your own...** in the Animal list on the Steps tab:

1. Open a frame showing the animal.
2. Name it, set the number of primary landmarks, name each one, and set how
   many semilandmarks go between it and the next.
3. Click the primary landmarks in order, fill in the semilandmarks, and drag
   any point onto the animal's edge.
4. Save. The profile goes in `files/profiles/` and becomes the selected
   animal.

While landmarking, **G** drops this shape onto a frame, ready to move,
flip, rotate and resize into place.

## Landmarking (step 4)

Pressing **Open** on step 4 opens the landmarking window, one frame at a
time. The checklist on screen shows what each frame still needs. Rainfish
saves as you go, so you can quit at any point and pick up where you left
off.

On each frame:

1. **Type the label.** Press **T**, type the animal's ID, and press
   **Enter**. You only need to do this on the first frame of each video;
   the label carries over to the rest.
2. **Mark the color standard.** Press **K** and click the centre of each
   patch in this order: white, light grey, mid grey (the darkest of the
   three greys), red, green, blue. Rainfish often finds the card by
   itself; if it's in the same place as on the previous frame, press **J**
   to reuse that position.
3. **Mark the scale.** Press **S** and click the two ends of the scale bar.
   If you use one square of the color standard as your scale, click the
   two ends of one square. Rainfish often finds this by itself too.
4. **Place the outline.** For the fish, Rainfish places all 43 landmarks
   automatically when it can find the outline. Otherwise, click the
   primary landmarks in order (7 for the fish; the prompt at the top
   names each one), or start from a shape with **G** (the default shape)
   or **P** (a previous frame's shape), then press **Space** to fill in
   and space out the points in between.
5. **Check and adjust.** Drag any point that's off the edge, then press
   **Space** to snap the outline to the detected animal and re-space the
   points. Use **M** to move the whole shape, **C** to clear it and place
   the primary landmarks again, or **A** to place every point by hand.
6. **Accept or skip.** Press **Enter** (or **N**) to accept and go to the
   next frame. Press **X** to skip a frame you can't landmark properly:
   the animal isn't side-on or is out of view, not all 6 colors are
   visible, or glare covers the animal. Skipped frames are recorded as
   unusable and left out of the color analysis.

Press **Q** or **Esc** at any time to save and quit.

### Keyboard shortcuts

| Step | Key | What it does |
|---|---|---|
| 1. Label | **T** | Type the animal's ID; **Enter** to confirm, **Esc** to cancel, **Backspace** to correct |
| 2. Color standard | **K** | Click the 6 patches in order: white, light grey, mid grey, red, green, blue |
| | **J** | Reuse the previous frame's color standard position |
| 3. Scale | **S** | Click the two ends of the scale bar (or of one color-standard square) |
| 4. Place the outline | *click* | Place the primary landmarks, in the order the prompt names them |
| | **Space** | Fill in the points between the primary landmarks |
| | **G** | Use the default shape for this animal (see below for adjusting it) |
| | **P** | Copy a previous frame's shape (see below for adjusting it) |
| | **A** | Place every point by hand, in order (all 43 for the fish) |
| 5. Check and adjust | *drag a point* | Move one point onto the edge |
| | **Space** | Snap the outline to the detected animal and space the points evenly, keeping the ones you've moved |
| | **E** | Turn on "Reset all": the next **Space** re-spaces every point, discarding moved ones |
| | **M** | Drag the whole shape at once |
| | **C** | Clear the primary landmarks and place them again |
| | **U** | Undo the last action |
| 6. Accept or skip | **Enter** or **N** | Accept this frame and go to the next one |
| | **X** | Skip this frame and record it as unusable |
| | **B** | Go back to the previous frame |
| Any time | **Q** or **Esc** | Save and quit; everything accepted so far is kept |

**Adjusting a shape from G or P** (the shape is shown as a preview until
you press Enter):

| Key | What it does |
|---|---|
| *drag* | Move the shape |
| **Left / Right arrows** | Scroll through the previous frames' shapes (the default shape is first) |
| **F** | Flip the shape, for an animal facing the other way |
| **[** **]** or **,** **.** | Rotate the shape |
| **+** **−** | Make the shape bigger or smaller |
| **R** | Undo the moves, flips and turns |
| **Enter** | Use the shape, then adjust single points as in step 5 |
| **Esc** | Cancel and go back |

**Moving around the frame:**

| Key or mouse | What it does |
|---|---|
| *mouse wheel* or **+** **−** | Zoom in and out |
| *right-drag* or **arrow keys** | Move around the frame |
| **0** | Fit the whole frame in the window |

## Running the tests

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
```

The tests cover landmark placement for the killifish scheme and custom
animals, animal profiles, frame extraction on a generated test video, the
configuration of the R scripts, the window's settings, and the R color
conversion and rate fitting on a synthetic dataset with a known answer.
Tests needing R (with `dplyr`) or a screen are skipped if those aren't
available. The same tests run automatically on GitHub, on Windows and
Linux, after every push.

## Repository layout

| Path | What it is |
|---|---|
| `files/rainfish_gui.py` | The Rainfish window: start here |
| `files/extract_frames.py` | Step 2: sharp, evenly spaced frames and their timings |
| `files/review_frames.py` | Step 3: frame review window |
| `files/find_animal_landmarks.py` | Step 4: landmarking for any animal profile |
| `files/find_fish_and_landmarks.py` | The original killifish-only landmarking script, kept unchanged |
| `files/make_animal_profile.py` | "Create your own" animal profile maker |
| `files/Colormesh_extraction.R` | Step 6: warping and color sampling with Colormesh |
| `files/CIE_conversion.R` | Step 6: RGB to CIE L\*a\*b\* |
| `files/plasticity_rates.R` | Step 7: rate and capacity per video |
| `files/render_colormaps.py`, `files/frame_sheets.py` | Step 7: pictures of the results |
| `files/profiles/` | Animal profiles (`killifish.json` is the built-in preset) |
| `files/assets/` | Logos and icon |
| `docs/images/` | The example frame used in this README (`docs/make_example_figure.py` labels it) |
| `tests/` | Automated tests |
| `example_videos.txt` | Link to five example killifish videos |

## About the project

### Contributing and support

Bug reports, questions and suggestions are welcome as
[GitHub issues](../../issues). See [CONTRIBUTING.md](CONTRIBUTING.md) for
how to report a problem, ask for help, or contribute changes.

### About the name

The name "Rainfish" is a local Trinidadian name for *Anablepsoides
hartii*, or the jumping guabine, a killifish that lives in brackish and
freshwater habitats in the Southern Caribbean and Northern South America.
The author created this program to study color change in *A. hartii*,
and dedicates the program to the continuous study of ecology, evolution,
and our natural world.

### Acknowledgements

The author would like to recognize the work of Trinidadian scientists and
naturalists, and thank Dr. Matthew Walsh for his guidance and support.

Rainfish's color workflow is adapted from the methods and code of Marcus
Lee and Matthew Walsh's study of coloration plasticity in Trinidadian
killifish. The color conversion in `CIE_conversion.R` is based on
`CIEconverter.R` by Marcus Lee.

- Lee, M., & Walsh, M. R. (2025). Non-parallel impacts of predators on the
  evolution of coloration plasticity in Trinidadian killifish.
  *Evolution*, 80(1), 216–229.
  [https://doi.org/10.1093/evolut/qpaf218](https://doi.org/10.1093/evolut/qpaf218)
- Lee, M., & Walsh, M. (2025). Data from: Non-parallel impacts of predators
  on the evolution of colouration plasticity in Trinidadian killifish
  [Dataset; code and data]. Dryad.
  [https://doi.org/10.5061/dryad.2547d7x39](https://doi.org/10.5061/dryad.2547d7x39)

Color sampling uses the
[Colormesh](https://CRAN.R-project.org/package=Colormesh) R package.

### AI usage statement

Generative AI (Claude Opus 5.5, by Anthropic) was used during development
to help write and revise code, automated tests and documentation,
including this README. All of the ideas, design decisions and changes are
the author's: the author conceived Rainfish and its workflow, directed
every change, and reviewed and tested the results.

### Citing Rainfish

If you use Rainfish in your research, please cite it. A citation will be
added here once the software paper is published.

### License

Rainfish is released under the [MIT License](LICENSE).
