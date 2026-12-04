"""Poster figure (not in the paper): why the tree traps the classical walker
but not the quantum one.

One piece of the tree: a parent, its two children ("kids") and their four
children. The walker starts spread evenly over the two kids and takes one
step along the edges.

  classical: each kid holds chance 1/2 and picks one of its 3 edges, so every
             edge carries 1/6. Chances add: 1/3 goes back, 2/3 goes forward.
  quantum:   each kid holds amplitude 1/sqrt(2) and pushes it along all 3
             edges. Amplitudes add and are squared afterwards: the parent
             gets (1/sqrt(2) + 1/sqrt(2))^2 = 2, the four grandchildren
             4 * (1/sqrt(2))^2 = 2.

Run:  python3 fig_merge.py   ->  figures/fig_merge.pdf, figures/fig_merge.png
"""
import numpy as np
import matplotlib.pyplot as plt

from common import BLUE, ORANGE, INK, INK2, style, save

PARENT = (0.0, 0.0)
KIDS = [(1.0, 1.0), (1.0, -1.0)]
GRAND = [(2.0, 1.5), (2.0, 0.5), (2.0, -0.5), (2.0, -1.5)]
R = 0.13  # vertex radius in data units


def arrow(ax, a, b, color):
    a, b = np.array(a), np.array(b)
    u = (b - a) / np.linalg.norm(b - a)
    ax.annotate("", xy=b - 1.25 * R * u, xytext=a + 1.25 * R * u,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.6,
                                shrinkA=0, shrinkB=0, mutation_scale=9))


def vertex(ax, xy, face):
    ax.add_patch(plt.Circle(xy, R, facecolor=face, edgecolor=INK2, lw=0.9, zorder=3))


def panel(ax, title, kid, parent, grand, back, forward, verdict):
    for k, kxy in enumerate(KIDS):
        arrow(ax, kxy, PARENT, BLUE)
        for g in GRAND[2 * k:2 * k + 2]:
            arrow(ax, kxy, g, ORANGE)
    vertex(ax, PARENT, "#d6e6f8")
    for xy in KIDS:
        vertex(ax, xy, "white")
    for xy in GRAND:
        vertex(ax, xy, "#fbdccf")

    # what each vertex holds before the step (kids) and receives (the others)
    for (x, y) in KIDS:
        ax.text(x, y + np.sign(y) * 0.33, kid, ha="center", va="center", fontsize=10)
    ax.text(PARENT[0] - 0.22, 0, parent, ha="right", va="center", fontsize=10, color=BLUE)
    for (x, y) in GRAND:
        ax.text(x + 0.22, y, grand, ha="left", va="center", fontsize=10, color=ORANGE)

    ax.text(1.0, 2.25, title, ha="center", va="center", fontsize=10, color=INK,
            fontweight="bold")
    ax.text(-1.35, -2.25, back, ha="left", va="center", fontsize=9.5, color=BLUE)
    ax.text(-1.35, -2.7, forward, ha="left", va="center", fontsize=9.5, color=ORANGE)
    ax.text(1.0, -3.3, verdict, ha="center", va="center", fontsize=10.5, color=INK,
            fontweight="bold")

    ax.set_xlim(-1.45, 3.1)
    ax.set_ylim(-3.6, 2.55)
    ax.set_aspect("equal")
    ax.axis("off")


def main():
    # the numbers shown in the figure
    edge = 0.5 / 3                      # classical: chance carried by one edge
    a = 1 / np.sqrt(2)                  # quantum: amplitude on each kid
    print(f"classical: back {2 * edge:.4f} (1/3), forward {4 * edge:.4f} (2/3)")
    print(f"quantum:   back (1/sqrt2 + 1/sqrt2)^2 = {(2 * a) ** 2:.2f}, "
          f"forward 4 x (1/sqrt2)^2 = {4 * a ** 2:.2f}")

    style()
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9), layout="constrained")
    panel(axes[0], "Classical walker: chances",
          kid="$1/2$",
          parent="$1/6+1/6$",
          grand="$1/6$",
          back="back:  $1/6+1/6=1/3$",
          forward=r"forward:  $4\times1/6=2/3$",
          verdict="forward wins 2 to 1: a valley")
    panel(axes[1], "Quantum walker: amplitudes",
          kid=r"$1/\sqrt{2}$",
          parent=r"$1/\sqrt{2}+1/\sqrt{2}$",
          grand=r"$1/\sqrt{2}$",
          back=r"back:  $(1/\sqrt{2}+1/\sqrt{2})^2=2$",
          forward=r"forward:  $4\times(1/\sqrt{2})^2=2$",
          verdict="even: a flat line")
    save(fig, "fig_merge")


if __name__ == "__main__":
    main()
