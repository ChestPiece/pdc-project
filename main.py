"""Benchmark serial vs parallel image processing and report speedup, efficiency and Amdahl's law.

Usage: python main.py [--images images] [--workers 1 2 4 8] [--repeats 3] [--limit N]
"""
import argparse
import csv
import os
import platform
import sys
from pathlib import Path

from pipeline import (amdahl, efficiency, list_images, parallel_fraction,
                      process_image, run_parallel, run_serial, speedup)

RESULTS = Path("results")
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"  # palette checked with the dataviz validator
INK, MUTED, GRID = "#191919", "#666666", "#e5e5e5"


def average(fn, repeats):
    return sum(fn() for _ in range(repeats)) / repeats


def style(ax, title, ylabel):
    ax.set_title(title, color=INK, loc="left")
    ax.set_xlabel("Worker processes (p)", color=MUTED)
    ax.set_ylabel(ylabel, color=MUTED)
    ax.grid(color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=MUTED)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)


def plot(rows, f, n_images):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ps = [r["p"] for r in rows]
    cores = os.cpu_count()
    title_note = f"{n_images} images, {cores} logical cores"

    fig, ax = plt.subplots(figsize=(7, 4.5))
    lines = [
        ("Measured", [r["speedup"] for r in rows], BLUE, "-", "o"),
        ("Ideal (S = p)", ps, ORANGE, "--", None),
        (f"Amdahl (f = {f:.2f})", [amdahl(f, p) for p in ps], AQUA, ":", None),
    ]
    for label, ys, color, ls, marker in lines:
        ax.plot(ps, ys, color=color, linestyle=ls, linewidth=2, marker=marker, markersize=8, label=label)
        ax.annotate(label, (ps[-1], ys[-1]), xytext=(6, 0), textcoords="offset points",
                    va="center", color=INK, fontsize=9)
    ax.set_xticks(ps)
    ax.set_xlim(right=ps[-1] * 1.35)
    style(ax, f"Speedup vs workers ({title_note})", "Speedup S = Ts / Tp")
    fig.tight_layout()
    fig.savefig(RESULTS / "speedup.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.axhline(1.0, color=MUTED, linestyle="--", linewidth=1)
    ax.annotate("ideal = 1.0", (ps[-1], 1.0), xytext=(0, 4), textcoords="offset points",
                ha="right", color=MUTED, fontsize=9)
    ax.plot(ps, [r["efficiency"] for r in rows], color=BLUE, linewidth=2, marker="o", markersize=8)
    for r in rows:
        ax.annotate(f"{r['efficiency']:.2f}", (r["p"], r["efficiency"]), xytext=(0, -16),
                    textcoords="offset points", ha="center", color=INK, fontsize=9)
    ax.set_xticks(ps)
    ax.set_ylim(0, 1.1)
    style(ax, f"Efficiency vs workers ({title_note})", "Efficiency E = S / p")
    fig.tight_layout()
    fig.savefig(RESULTS / "efficiency.png", dpi=150)
    plt.close(fig)


def before_after(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image, ImageOps

    out = process_image(path)
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, img, title in zip(axes, [Image.open(path), ImageOps.autocontrast(Image.open(out), cutoff=1)],
                                ["Original", "Grayscale + blur + edges (brightened for display)"]):
        ax.imshow(img, cmap="gray")
        ax.set_title(title, color=INK)
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(RESULTS / "sample_before_after.png", dpi=150)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Serial vs parallel image processing benchmark.")
    parser.add_argument("--images", default="images", help="folder of input images (default images/)")
    parser.add_argument("--workers", type=int, nargs="+", default=[1, 2, 4, 8], help="worker counts to test")
    parser.add_argument("--repeats", type=int, default=3, help="runs per setting, averaged (default 3)")
    parser.add_argument("--limit", type=int, help="use only the first N images (quick demo)")
    args = parser.parse_args()

    paths = list_images(args.images)[:args.limit]
    if not paths:
        print(f"No images in {args.images}/. Run: python get_images.py")
        sys.exit(1)
    workers = sorted(set(args.workers))
    RESULTS.mkdir(exist_ok=True)

    print(f"CPU logical cores: {os.cpu_count()} | Python {platform.python_version()} | "
          f"{len(paths)} images | {args.repeats} repeats each")
    print("Running serial baseline...")
    ts = average(lambda: run_serial(paths), args.repeats)
    rows = []
    for p in workers:
        print(f"Running parallel with p = {p}...")
        tp = average(lambda: run_parallel(paths, p), args.repeats)
        s = speedup(ts, tp)
        rows.append({"p": p, "time_s": tp, "speedup": s, "efficiency": efficiency(s, p)})

    # f is estimated from the largest p that still fits the cores (p=2 alone is too noisy)
    fits = [r for r in rows if 1 < r["p"] <= os.cpu_count() and r["speedup"] > 1]
    base = fits[-1] if fits else None
    f = min(parallel_fraction(base["speedup"], base["p"]), 1.0) if base else 0.0
    for r in rows:
        r["amdahl"] = amdahl(f, r["p"])

    print(f"\nSerial time Ts = {ts:.3f} s | estimated parallel fraction f = {f:.2f}"
          + (f" (from p = {base['p']})" if base else ""))
    print(f"{'p':>3} | {'time (s)':>9} | {'speedup':>7} | {'efficiency':>10} | {'Amdahl':>6}")
    print("-" * 49)
    for r in rows:
        print(f"{r['p']:>3} | {r['time_s']:>9.3f} | {r['speedup']:>7.2f} | {r['efficiency']:>10.2f} | {r['amdahl']:>6.2f}")

    with open(RESULTS / "results.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["p", "time_s", "speedup", "efficiency", "amdahl", "serial_time_s", "f"])
        writer.writeheader()
        for r in rows:
            writer.writerow({**{k: round(v, 4) for k, v in r.items()}, "serial_time_s": round(ts, 4), "f": round(f, 4)})

    plot(rows, f, len(paths))
    before_after(paths[0])
    print(f"\nSaved: {RESULTS}/results.csv, speedup.png, efficiency.png, sample_before_after.png")
    print("Edge images saved in output/")


if __name__ == "__main__":
    main()
