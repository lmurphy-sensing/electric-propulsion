"""Run with python scaling_figures.py. Requires numpy and matplotlib."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Same baseline as magnetization_study.py. SI units throughout.
V_d, L, B0 = 300, 0.030, 0.020
L_range = np.linspace(0.005, 0.050, 500)
E_range = V_d / L_range
out = Path(__file__).resolve().parent

# Figure 3: vary axial length, holding the voltage fixed.
B_scaled = B0 * L / L_range
v_fixed = E_range / B0
v_scaled = E_range / B_scaled
np.testing.assert_allclose(v_scaled, V_d / (B0 * L))

# Figure 4: only the inner and outer cylindrical walls are counted.
# Under uniform scaling, area scales as s^2 and volume as s^3.
s = np.linspace(0.2, 1, 401)
area_ratio = s**2
volume_ratio = s**3
wall_ratio = area_ratio / volume_ratio
# With fixed radii, both sidewall area and volume scale as s.
length_only = s / s
np.testing.assert_allclose(wall_ratio, 1 / s)

def draw(x, first, second, labels, title, axes, marks, filename):
    fig, ax = plt.subplots(figsize=(8, 4.7), constrained_layout=True)
    for y, label, color, style in zip([first, second], labels,
                                      ['#17568d', '#ae471b'], ['-', '--']):
        ax.plot(x, y, style, lw=2.5, color=color, label=label)
    for a, b, note in marks:
        ax.scatter(a, b, color='#142f46', zorder=4)
        ax.annotate(note, (a, b), xytext=(7, 8), textcoords='offset points')
    ax.set(xlabel=axes[0], ylabel=axes[1], ylim=(0, max(first)*1.1))
    ax.set_title(title, loc='left', weight='bold', pad=12)
    ax.grid(alpha=0.2)
    ax.legend(frameon=False, loc='upper right')
    ax.spines[['top', 'right']].set_visible(False)
    fig.savefig(out / filename, dpi=220)

draw(L_range*1000, v_fixed/1000, v_scaled/1000,
     ['Fixed field (20 mT)', 'Scaled field (constant BL)'],
     'Drift speed at a fixed discharge voltage of 300 V',
     ['Channel length (mm)', 'E × B drift speed (km/s)'],
     [(15, 1000, '15 mm, fixed field'), (30, 500, 'Baseline')],
     'fig3_drift.png')
draw(s, wall_ratio, length_only,
     ['All dimensions scaled', 'Axial length only'],
     'Channel sidewall area per unit plasma volume',
     ['Scale factor s (1 = original size)', 'Area / volume relative to baseline'],
     [(0.5, 2, 'Half size: 2×'), (0.5, 1, 'Half length: 1×')],
     'fig4_walls.png')
plt.show()
