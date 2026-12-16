# Parallel Image Processing Using Python Multiprocessing

PDC Lab (CSDC-471L) project, BSCS-7, NUML.
Team: Anas Altaf (lead), Hammad Ansar, Muhammad Samiullah, Abu Turab.

The program applies the same filter chain (grayscale, Gaussian blur, edge detection) to a folder of images.
It runs the job once serially and then with a `multiprocessing.Pool` of p workers.
It measures the time of each run and reports speedup, efficiency and the Amdahl's law prediction.

## Setup

```
pip install -r requirements.txt
python get_images.py        # downloads 150 free photos (1024x768) into images/
python main.py              # runs the benchmark
```

## Options

| Command | What it does |
|---|---|
| `python main.py` | Full benchmark: serial, then p = 1, 2, 4, 8, each run 3 times and averaged |
| `python main.py --limit 20 --repeats 1` | Quick demo on 20 images |
| `python main.py --workers 1 2 3 4` | Choose the worker counts |
| `python main.py --images my_photos` | Use another image folder |
| `python get_images.py --count 200` | Download a different number of images (existing files are skipped) |
| `python -m unittest test_pipeline -v` | Run the tests |

## Output

- Printed table: p, time, speedup, efficiency, Amdahl prediction.
- `results/results.csv`: the same table.
- `results/speedup.png`: measured speedup, ideal line (S = p) and Amdahl curve.
- `results/efficiency.png`: efficiency for each p.
- `results/sample_before_after.png`: one image before and after the filters.
- `output/`: the filtered images.

## Formulas

- Speedup: S = Ts / Tp (Ts = serial time, Tp = parallel time with p workers)
- Efficiency: E = S / p
- Amdahl's law: S = 1 / ((1 - f) + f / p), f = parallel fraction of the work.
  The program estimates f from the measured speedup at the largest p that fits the CPU cores, then draws the curve.

## Files

| File | Purpose |
|---|---|
| `pipeline.py` | `process_image`, `run_serial`, `run_parallel` and the metric functions |
| `main.py` | Command line program: benchmark, table, CSV, graphs |
| `get_images.py` | Downloads the dataset |
| `test_pipeline.py` | Tests: parallel output equals serial output, metric math, edge cases |

## Results (run on 2026-12-16, 150 images, 4 logical cores, 5 repeats)

| p | time (s) | speedup | efficiency | Amdahl |
|---|---|---|---|---|
| 1 | 8.982 | 0.90 | 0.90 | 1.00 |
| 2 | 6.120 | 1.32 | 0.66 | 1.58 |
| 4 | 3.611 | 2.24 | 0.56 | 2.24 |
| 8 | 3.381 | 2.39 | 0.30 | 2.82 |

Serial time Ts = 8.075 s. Estimated parallel fraction f = 0.74.

What the numbers show:
- p = 1 is slower than the serial loop because starting the pool and sending data to the worker costs time.
- Speedup grows up to 4 workers, the number of cores.
- With 8 workers on 4 cores, speedup barely improves and efficiency halves: the extra processes only wait for a free core.
- Times change between runs because other programs share the CPU. Close other programs and use more repeats for steadier numbers.

## Notes

- All main code is inside `if __name__ == "__main__":` because Windows starts worker processes with "spawn".
- Out of scope: GPU, MPI, GUI, video.

## Roles

- Anas Altaf: design, parallel Pool version, integration
- Hammad Ansar: serial baseline + image filters
- Muhammad Samiullah: benchmarking, speedup/efficiency graphs
- Abu Turab: dataset, testing, documentation + slides
