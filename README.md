<p align="center">
  <img src="files/assets/rainfish_splash.png" alt="Rainfish - Open-Source Software for Animal Color Change Videos" width="640">
</p>

# Rainfish

**Open-source software for measuring animal color change from video.**

<!-- After the repository is on GitHub, replace OWNER/REPO below to show the test status. -->
<!-- [![tests](https://github.com/OWNER/REPO/actions/workflows/tests.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/tests.yml) -->

Rainfish turns videos of an animal changing color into numbers: how fast it
changed (the rate) and how far (the capacity). It takes you from raw videos
to results in one window, checking each step before the next one unlocks:

1. **Videos**: put the videos in a project folder.
2. **Extract frames**: pull sharp, evenly spaced frames from each video,
   recording each frame's true time, plus an optional extra frame at a time
   you choose (for example, the end of a trial).
3. **Review**: look over each video's frames and drop or replace bad ones.
4. **Landmark**: place landmarks around the animal's outline on each frame,
   with automatic detection for the built-in killifish scheme, a default
   shape to drag into place, and checks for the color standard, scale bar
   and label (each can be switched off).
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
| `tests/` | Automated tests |

## Contributing and support

Bug reports, questions and suggestions are welcome as
[GitHub issues](../../issues). See [CONTRIBUTING.md](CONTRIBUTING.md) for
how to report a problem, ask for help, or contribute changes.

## Citing Rainfish

If you use Rainfish in your research, please cite it. A citation will be
added here once the software paper is published.

## License

Rainfish is released under the [MIT License](LICENSE).

The color conversion in `CIE_conversion.R` is based on `CIEconverter.R` by
Marcus Lee. Color sampling uses the
[Colormesh](https://CRAN.R-project.org/package=Colormesh) R package.
