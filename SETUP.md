# Setup — Divytosh Upadhyay GitHub Profile

This package is intended for the profile repository **`Divya-techie-cmd/Divya-techie-cmd`**. GitHub displays the repository README on the profile when the repository name matches the account username.

## 1. Install the portrait generator

Requirements: Python 3.9 or newer.

```bash
python -m pip install --upgrade Pillow
```

## 2. Generate or regenerate `portrait.gif`

The included `portrait.gif` was generated from the actual portrait image supplied for this profile. To regenerate it later, keep your source photo on your own computer (for example, name it `profile-source.webp`) and run:

```bash
python generate_portrait.py profile-source.webp
```

Optional quality controls:

```bash
python generate_portrait.py profile-source.webp --output portrait.gif --size 560 --grid 140 --frames 16 --duration 90
```

- `--size`: output width/height in pixels.
- `--grid`: dot-grid resolution; higher values retain more detail and increase render time.
- `--frames`: number of animation frames.
- `--duration`: milliseconds per frame.

The script uses Pillow only, reads the image locally, writes an infinitely looping GIF, and validates that the result contains multiple frames. It does not upload the source image.

**Privacy recommendation:** do not commit your original photograph/source image to a public GitHub repository. The finished `portrait.gif` is included in this package; keep the source photo locally and out of Git.

## 3. Upload the profile files

Copy the package contents into the root of your profile repository. Keep the `.github/workflows/snake.yml` path intact.

```bash
git add README.md portrait.gif generate_portrait.py SETUP.md .github/workflows/snake.yml
git commit -m "Build animated AI engineer GitHub profile"
git push origin main
```

If your default branch is not `main`, push to your actual default branch instead.

## 4. Enable the contribution snake workflow

1. Open the repository on GitHub.
2. Go to **Settings → Actions → General → Workflow permissions**.
3. Ensure workflows have permission to read and write repository contents. The workflow also declares `contents: write`.
4. Open **Actions → Generate Contribution Snake**.
5. Select **Run workflow** once to generate the first files.
6. After it succeeds, GitHub creates/updates the `output` branch with:
   - `github-snake.svg`
   - `github-snake-dark.svg`

The workflow also runs daily on its schedule. The README uses the raw URLs from that `output` branch, so the snake will appear after the first successful run. GitHub organization policies may restrict write permissions or third-party Actions; if so, an owner must allow the workflow/action.

## 5. Verify the profile

- Confirm `portrait.gif` exists in the repository root and animates when opened.
- Confirm README uses `./portrait.gif` (not `portrait.png`).
- Confirm the `output` branch contains both snake SVG files after the workflow runs.
- Open the profile page: <https://github.com/Divya-techie-cmd>.

## External service note

GitHub Stats, Streak Stats, Activity Graph, Trophies, Typing SVG, Capsule Render, visitor counter, and Skill Icons are third-party hosted services. Their availability, rate limits, themes, and response times are outside this repository's control. If one service is temporarily unavailable, the rest of the README and the local portrait GIF continue to work.
