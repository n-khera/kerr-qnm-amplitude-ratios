# Kerr quasinormal-mode amplitude ratios

These data accompany the two papers below. This release contains the
dimensionless spherical strain couplings $M_f^2 R^Q_{\ell m}$ for three
cubic Kerr mode families.

| Parent product | HDF5 file |
| --- | --- |
| $I_0^2\bar I_0$ | `2201_2201_2-20-1.h5` |
| $I_0 I_1\bar I_0$ | `2201_2211_2-20-1.h5` |
| $I_1^2\bar I_1$ | `2211_2211_2-21-1.h5` |

All 17 contributing channels cover $\chi_f=0$ through $0.9$. The spin
spacing is $0.05$ in `N32_L24_MF2` and $0.1$ in `N64_L32_MF4`.

## Citation

If you use these data, please cite both papers.

1. Neev Khera and Huan Yang, *Cubic Quasinormal Modes in the Black-Hole Ringdown* (2026). [arXiv:2610.20547](https://arxiv.org/abs/2610.20547)
2. Neev Khera and Huan Yang, *Nonlinear Quasinormal Modes of Kerr Black Holes* (2026), companion methods manuscript.

## Files

Each HDF5 file holds one canonical parent family, also found in the root attributes `mode1`,
`mode2`, and `mode3`. The root also stores the output `m`.

For example, `2201_2211_2-20-1.h5` stores `(2,2,0,1)`, `(2,2,1,1)`, and
`(2,-2,0,-1)`. A minus sign
in a channel replaces the corresponding mode by the complex conjugate of
its mirror. For `++-`, the last factor is therefore the conjugate of
`(2,2,0,1)`.

Each resolution group stores its numerical settings as attributes. Within a
channel such as `N64_L32_MF4/++-`, `chi_f` gives the available spins and
`omega` gives the complex nonlinear frequency $M_f\omega_Q$ at each of those
spins. The frequency is shared by all channels of a family at a given spin.
`ell` gives the output multipoles, and `ratio` is a complex array with axes
`[spin, multipole]`. `MF2` and `MF4` describe the calculation precision.
The stored complex values have two 64-bit components.

Spin coverage may differ by channel and resolution. The all-conjugated
channel has zero analytic amplitude and contributes zero to the sum.

## Plotting example

From this folder, with NumPy, h5py, and Matplotlib installed, run

```sh
python plot_example.py
```

The example plots an individual channel and the nonprecessing sum.
`nonprecessing_sum` finds the channels from the groups, factors out the
amplitudes of the three stored unbarred parents, and applies the corresponding
parity factors. It sums at spins where all contributing channels are present.
