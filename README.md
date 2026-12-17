# E91 Quantum Mechanics

Numerical material for the two figures in S. P. Sorella's manuscript
*An Exactly Solvable Oscillator Realization of E91: Bell-Correlation Degradation under a von Neumann Eavesdropping Attack*.

| Figure | Data | Figure included in the manuscript |
| --- | --- | --- |
| 1. Fixed-setting Bell–CHSH magnitude | [chsh.csv](chsh.csv) | [CHSH_manuscript.pdf](CHSH_manuscript.pdf) |
| 2. Holevo information of the vacuum pointer | [holevo.csv](holevo.csv) | [Holevo_manuscript.pdf](Holevo_manuscript.pdf) |

The CSV files sample the manuscript's analytic expressions on a grid with spacing
0.001 in the magnitude of the integrated coupling. The figure ranges are 0 to 3
for CHSH and 0 to 1 for Holevo. The marked critical coupling is the square root
of ln(1 + sqrt(2)), approximately 0.938815. At this coupling, the fixed CHSH
statistic reaches 2 and the Holevo information is approximately 0.872429 bit
per raw-key bit.

Run the reproduction script with Python 3:

    python3 reproduce.py

With Matplotlib installed, generate both plots as well:

    python3 reproduce.py --plots

The script was reconstructed from the manuscript equations. It reproduces the
curves and critical point. The original figure PDFs are included separately.
