"""Regenerate Figs. S6–S9 from the tables distributed with the supplement."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.special import erf
from scipy.optimize import minimize_scalar
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.linewidth': .7, 'pdf.fonttype': 42, 'axes.titleweight': 'medium',
                     'axes.labelcolor': '#192a3b', 'text.color': '#192a3b'})


def save(fig, name):
    for ext in ('pdf', 'png'):
        fig.savefig(ROOT / 'figures' / f'{name}.{ext}', bbox_inches='tight', dpi=300)
    plt.close(fig)


def widths():
    table = pd.read_csv(ROOT / 'data/sigma_policies_paper_summary.csv')
    fig, axes = plt.subplots(1, 2, figsize=(7.3, 3.15), layout='constrained')
    for ax, title in zip(axes, ['(a) Held-out pairs', '(b) Paired differences']):
        ax.set_title(title, loc='left')
        ax.axhline(0, lw=.7, color='.3')
        ax.grid(axis='y', color='.9', lw=.6)
        ax.set_xlabel('Reinforcement delay (ms)')
        ax.set_xticks([0, 4, 8, 12, 16])
    for key, label, color, marker in [('analytical', 'Analytical', '#34435d', 'o'),
                                      ('fixed_lopo', 'Fixed', '#c25518', 's'),
                                      ('per_separation_lopo', 'By separation', '#007f79', '^')]:
        for i, ax in enumerate(axes):
            if i and key == 'analytical':
                continue
            q = ('analytical_minus_' if i else '') + key
            a = table[table.quantity == q].sort_values('estimate_delay_ms')
            assert len(a) == 8 and a.n_pairs.eq(6).all()
            x, y, sem = a.estimate_delay_ms, a['mean'], a['sem']
            ax.fill_between(x, y-sem, y+sem, color=color, alpha=.13, lw=0)
            ax.plot(x, y, marker=marker, ms=4.5, lw=1.4, label=label, color=color, mfc='white')
    axes[0].set_ylabel('Mean ΔMBSTOI')
    axes[1].set_ylabel('Analytical minus selected')
    for ax in axes:
        ax.legend(frameon=False, loc='lower left', fontsize=8)
    save(fig, 'figS6_width_validation')


def contrast(r, phi):
    t = 1 / (np.sqrt(2)*r)
    tail = erf(1.5*t) if phi <= 120 else 2*erf(180*t/phi)-erf((360/phi-1.5)*t)
    return r*np.sqrt(np.pi/2)*(3*erf(.5*t)-tail)


def analytical():
    fig, ax = plt.subplots(figsize=(6.1, 3.1), layout='constrained')
    grid = np.linspace(.05, .85, 800)
    for phi, style, color in zip([120, 140, 160, 180], ['-', '--', '-.', ':'],
                                 ['#20365b', '#007d75', '#a45708', '#953963']):
        r = minimize_scalar(lambda x: -contrast(x, phi), bounds=(.05, .85), method='bounded').x
        label = 'φ ≤ 120°' if phi == 120 else f'φ = {phi}°'
        ax.plot(grid, contrast(grid, phi), style, lw=1.8, color=color, label=label)
        ax.scatter(r, contrast(r, phi), color=color, edgecolor='white', zorder=5, s=42)
    ax.set(xlabel='Normalized width σ/φ', ylabel=r'$\overline{\Delta\mathrm{TIR}}/G$')
    ax.legend(frameon=False, ncol=2, loc='lower right')
    ax.grid(axis='y', color='.9', lw=.6)
    save(fig, 'figS7_analytical_width')


def rotations():
    table = pd.read_csv(ROOT / 'data/repeated_rotations.csv')
    for profiles, limit, name in [(['MBSTOI'], .016, 'figS8_rotation_mbstoi'),
                                   (['NH', 'N3', 'S2'], .030, 'figS9_rotation_haspi')]:
        fig, axes = plt.subplots(len(profiles), 3, squeeze=False, figsize=(7.25, 3.5 if len(profiles)==1 else 5),
                                 layout='constrained', sharex=True, sharey=True)
        for i, profile in enumerate(profiles):
            for j, speed in enumerate([30, 60, 120]):
                ax = axes[i,j]
                a = table[(table.profile == profile) & (table.angular_velocity_deg_s == speed)]
                z = a.pivot(index='source_separation_deg', columns='control_delay_ms', values='mean')
                assert z.notna().all().all()
                im = ax.imshow(z, aspect='auto', interpolation='nearest', cmap='RdBu', vmin=-limit, vmax=limit)
                ax.set_xticks(range(len(z.columns)), z.columns.astype(int), fontsize=8)
                ax.set_yticks(range(len(z)), z.index.astype(int), fontsize=8)
                ax.tick_params(length=0)
                for spine in ax.spines.values():
                    spine.set_visible(False)
                if not i:
                    ax.set_title(f'{speed}°/s')
                if not j and len(profiles)>1:
                    ax.set_ylabel(profile, rotation=0, labelpad=15, va='center', weight='bold')
        fig.supxlabel('Head-tracking delay (ms)', fontsize=10)
        fig.supylabel('Angular separation (°)', fontsize=10)
        cb = fig.colorbar(im, ax=axes, shrink=.88, aspect=28, pad=.02, ticks=np.linspace(-limit,limit,5))
        cb.ax.yaxis.set_major_formatter(FormatStrFormatter('%.3f'))
        cb.set_label('Change in MBSTOI' if len(profiles)==1 else 'Change in level-matched ΔHASPI')
        save(fig, name)


if __name__ == '__main__':
    widths()
    analytical()
    rotations()
