"""Generate the numerical data for the two figures in E91-QM."""
import argparse
import csv
import math
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent
LOCAL_BOUND = 2.0
CRITICAL_COUPLING = math.sqrt(math.log(1 + math.sqrt(2)))


def fixed_chsh(coupling):
    return math.sqrt(2) * (1 + math.exp(-coupling**2))


def holevo(coupling):
    # Evaluate the smaller eigenvalue without cancellation near zero.
    smaller = -math.expm1(-coupling**2) / 2
    if smaller == 0.0:
        return 0.0
    return -(smaller * math.log(smaller) +
             (1 - smaller) * math.log1p(-smaller)) / math.log(2)


def sample(stop, evaluate):
    return [(index / 1000, evaluate(index / 1000))
            for index in range(round(stop * 1000) + 1)]


def write_csv(name, column, rows):
    with (DIRECTORY / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(('abs_lambda', column))
        writer.writerows(rows)


def plot(chsh_rows, holevo_rows):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(6, 3.4), layout='constrained')
    ax.plot(*zip(*chsh_rows), label='Fixed CHSH')
    ax.axhline(LOCAL_BOUND, color='0.35', linestyle='--', label='Local bound')
    ax.axvline(CRITICAL_COUPLING, color='0.55', linestyle=':', label=r'$\lambda_c$')
    ax.plot(CRITICAL_COUPLING, LOCAL_BOUND, 'o', color='C0')
    ax.set(xlim=(0, 3), xlabel=r'Integrated coupling $|\lambda|$', ylabel=r'$S(\lambda)$')
    ax.legend()
    fig.savefig(DIRECTORY / 'CHSH_reproduced.pdf')
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 3.4), layout='constrained')
    ax.plot(*zip(*holevo_rows), label='Holevo information')
    ax.axvline(CRITICAL_COUPLING, color='0.55', linestyle=':', label=r'$\lambda_c$')
    ax.plot(CRITICAL_COUPLING, holevo(CRITICAL_COUPLING), 'o', color='C0')
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel=r'Integrated coupling $|\lambda|$',
           ylabel=r'$\chi(Z_B:E)$ (bits)')
    ax.legend()
    fig.savefig(DIRECTORY / 'Holevo_reproduced.pdf')
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--plots', action='store_true', help='Also render PDFs using Matplotlib.')
    args = parser.parse_args()
    chsh_rows = sample(3, fixed_chsh)
    holevo_rows = sample(1, holevo)
    write_csv('chsh.csv', 'S_fixed', chsh_rows)
    write_csv('holevo.csv', 'chi_bits', holevo_rows)
    if args.plots:
        plot(chsh_rows, holevo_rows)

    print(f'lambda_c = {CRITICAL_COUPLING:.10f}')
    print(f'S(lambda_c) = {fixed_chsh(CRITICAL_COUPLING):.10f}')
    print(f'chi(lambda_c) = {holevo(CRITICAL_COUPLING):.10f} bits')


if __name__ == '__main__':
    main()
