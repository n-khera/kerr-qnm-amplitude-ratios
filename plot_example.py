"""Plot an individual cubic channel and its nonprecessing channel sum."""

from pathlib import Path

import h5py
import matplotlib.pyplot as plt
import numpy as np


MODE_ATTRIBUTES = ("mode1", "mode2", "mode3")


def channel_ratio(resolution, channel, ell):
    """Return spin and M_f^2 R for one channel and output multipole."""
    group = resolution[channel]
    column = np.flatnonzero(group["ell"][:] == ell)[0]
    return group["chi_f"][:], group["ratio"][:, column]


def nonprecessing_sum(resolution, ell):
    """Return the common spins and their nonprecessing couplings."""
    family = resolution.file
    parent_ells = np.array([family.attrs[name][0] for name in MODE_ATTRIBUTES])
    channels = sorted({channel for grid in family.values() for channel in grid})
    series = {channel: channel_ratio(resolution, channel, ell) for channel in channels}
    spins = series[channels[0]][0]
    for channel_spins, _ in series.values():
        spins = np.intersect1d(spins, channel_spins)

    total = np.zeros(spins.size, dtype=complex)
    for channel, (channel_spins, ratio) in series.items():
        # Factor out the amplitudes of the stored unbarred parent modes.
        barred = np.array(list(channel)) == "-"
        parity = (-1) ** parent_ells[barred].sum()
        total += parity * ratio[np.searchsorted(channel_spins, spins)]
    return spins, total


path = Path(__file__).with_name("2201_2211_2-20-1.h5")
channel, ell = "++-", 2
with h5py.File(path, "r") as family:
    modes = [tuple(map(int, family.attrs[name])) for name in MODE_ATTRIBUTES]
    resolution = family["N64_L32_MF4"]
    spins, ratio = channel_ratio(resolution, channel, ell)
    sum_spins, total = nonprecessing_sum(resolution, ell)

figure, axes = plt.subplots(2, 1, sharex=True, layout="constrained")
for axis, part, label in zip(axes, (np.real, np.imag), ("Re", "Im")):
    axis.plot(spins, part(ratio), "o-", label=f"Channel {channel}")
    axis.plot(sum_spins, part(total), "s--", label="Nonprecessing sum")
    axis.set_ylabel(f"{label} of dimensionless coupling")
axes[0].legend()
axes[-1].set_xlabel(r"Remnant spin $\chi_f$")
figure.suptitle(", ".join(map(str, modes)))
plt.show()
