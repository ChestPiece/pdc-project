# PDC Lab Project: Parallel Image Processing Using Python Multiprocessing

Course: Parallel & Distributed Computing Lab (CSDC-471L), BSCS-7, NUML.
Team (4): Anas Altaf (lead), Hammad Ansar, Muhammad Samiullah, Abu Turab.
Maps to outline Week 5 "Multiprocessing for Parallel Processing" + CLO-1, CLO-2, CLO-3.

## Status (2026-12-16)
- DONE: proposal `PDC_Project_Proposal.pdf` (5 pages) and deck `PDC_Project_Presentation.pptx` (12 slides, speaker notes).
- DONE 2026-12-16: project code + tests + real results (`results/`, numbers in `README.md`).
- Title page blanks still to fill by hand: roll numbers, "Submitted to" (instructor), submission date.
- NEXT: add a real results slide to the deck and write the final report (only on user go). Git repo: private https://github.com/ChestPiece/pdc-project (branch main, pushed 2026-12-16).

## How to run the project
Open a terminal in the `pdc-project` folder, then:

1. Install the libraries (once):
   ```
   pip install -r requirements.txt
   ```
2. Download the 150 test images into `images/` (once; a rerun skips files already there):
   ```
   python get_images.py
   ```
3. Run the tests (should print 6 tests, OK):
   ```
   python -m unittest test_pipeline -v
   ```
4. Run the full benchmark (about 3 to 5 minutes; prints the table and writes `results/`):
   ```
   python main.py
   ```
   Quick demo for class (under a minute): `python main.py --limit 20 --repeats 1`

Options for `main.py`:
- `--images DIR` image folder (default `images`)
- `--workers 1 2 4 8` worker counts to test (default `1 2 4 8`)
- `--repeats N` runs per setting, averaged (default 3; the README numbers used 5)
- `--limit N` use only the first N images

Outputs:
- `output/`: the filtered images (grayscale, blur, edges)
- `results/results.csv`: the table (time, speedup, efficiency, Amdahl)
- `results/speedup.png`, `results/efficiency.png`: the graphs
- `results/sample_before_after.png`: one image before and after the filter

If `main.py` says "No images in images/", run step 2 first.

## Files
- `build_proposal.py`: regenerates the PDF (reportlab). `python build_proposal.py`
- `build_deck.js`: regenerates the PPTX (pptxgenjs). Needs `npm install pptxgenjs` next to it first, and the `anthropic-skills:pptx` skill's `scripts/apply_theme.js` (path hard-coded at top of the file). Rendering check: run LibreOffice `soffice.exe --headless --convert-to pdf` directly (the skill's `soffice.py` wrapper fails on Windows: no AF_UNIX).
- Edit text in the scripts, then rebuild. Do not hand-edit the PDF/PPTX.
- Code: `pipeline.py` (filter, serial/parallel runners, metrics), `main.py` (CLI benchmark, table, CSV, graphs), `get_images.py` (downloads 150 picsum photos to `images/`), `test_pipeline.py` (`python -m unittest test_pipeline -v`, 6 tests). `README.md` has setup, formulas and the real results.
- Run: `python main.py` (full, ~3-5 min) or `python main.py --limit 20 --repeats 1` (quick). Any run overwrites `results/`; rerun the full one before using results in documents.
- Results vary run to run (shared CPU). f for the Amdahl curve comes from the largest p <= cpu_count; p=2 alone was too noisy (once gave S > 2, f clipped to 1).
- Chart colors validated with the `dataviz` skill validator: measured `#257de0`, ideal `#f47230` dashed, Amdahl `#00b894` dotted, direct end labels.

## What to build (as promised in the proposal, keep it matching)
- Dataset: one fixed folder of 100-200 similar-size images (free photos), e.g. `images/`; output to `output/`.
- `process_image(path)`: Pillow, open, grayscale, Gaussian blur, edge detect (`ImageFilter.FIND_EDGES`), save.
- Serial version: plain loop over all images, gives Ts.
- Parallel version: `multiprocessing.Pool(p).map(process_image, paths)` for p = 1, 2, 4, 8.
- Main code inside `if __name__ == "__main__":` (Windows uses spawn).
- Timing: `time.perf_counter()`, repeat each run several times, use the average; record physical/logical core count (`os.cpu_count()`).
- Metrics: speedup S = Ts/Tp, efficiency E = S/p, compare with Amdahl S = 1/((1-f) + f/p).
- Matplotlib graphs: speedup vs p (with ideal line) and efficiency vs p.
- Tools: Python 3, Pillow, multiprocessing, time, Matplotlib, VS Code + Git. No GPU, no MPI (out of scope).
- Goal: ~60 lines, simple, readable by all 4 members.

## Roles
- Anas Altaf: design, parallel Pool version, integration
- Hammad Ansar: serial baseline + image filters
- Muhammad Samiullah: benchmarking, speedup/efficiency graphs
- Abu Turab: dataset, testing, documentation + slides

## Timeline (from proposal)
Week 1 study + dataset, Week 2 serial, Week 3 parallel, Week 4 benchmarks + graphs, Week 5 report + demo.

## Rules
- Never put invented benchmark numbers in any document. Slide 11 chart is theory only (labelled "not measured"); replace or add real results after running the code.
- After real results exist: add a results slide/section with real tables and graphs (final report).
- User opens files in Google Drive; deliver PDF + PPTX.
- Skills: `anthropic-skills:pdf`, `anthropic-skills:pptx` for documents; `karpathy-guidelines` + `ponytail` for the code.
