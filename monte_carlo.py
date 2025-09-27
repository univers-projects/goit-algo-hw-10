from __future__ import annotations

import math
from dataclasses import dataclass
from scipy.integrate import quad
import numpy as np


def f(x: np.ndarray | float) -> np.ndarray | float:
    """Integrand: f(x) = x^2."""
    return x ** 2


def analytic_integral(a: float, b: float) -> float:
    """Analytic integral of x^2: ∫ x^2 dx = x^3 / 3."""
    return (b**3 - a**3) / 3.0


@dataclass
class MonteCarloResult:
    estimate: float
    std_error: float
    ci_low: float
    ci_high: float
    n_samples: int


def monte_carlo_integral(
    a: float,
    b: float,
    n_samples: int,
    seed: int | None = None,
) -> MonteCarloResult:

    rng = np.random.default_rng(seed)
    u = rng.uniform(a, b, size=n_samples)
    fu = f(u)

    estimate = (b - a) * float(np.mean(fu))
    std_f = float(np.std(fu, ddof=1))
    std_error = (b - a) * std_f / math.sqrt(n_samples)
    ci_low = estimate - 1.96 * std_error
    ci_high = estimate + 1.96 * std_error

    return MonteCarloResult(
        estimate=estimate,
        std_error=std_error,
        ci_low=ci_low,
        ci_high=ci_high,
        n_samples=n_samples,
    )


def try_quad(a: float, b: float) -> tuple[float, float] | None:
    """
    Try to compute the integral using SciPy's quad.
    Returns (value, abs_error) or None if SciPy is not installed.
    """
    val, err = quad(lambda x: x**2, a, b)
    return float(val), float(err)


def maybe_plot(a: float, b: float, title: str, save_path: str | None = None) -> None:
    """Plot f(x) and shade the area under the curve from a to b."""
    import matplotlib.pyplot as plt

    xs = np.linspace(a - 0.5, b + 0.5, 400)
    ys = f(xs)

    fig, ax = plt.subplots()
    ax.plot(xs, ys, linewidth=2, label="f(x) = x^2")

    fill_x = np.linspace(a, b, 400)
    fill_y = f(fill_x)
    ax.fill_between(fill_x, fill_y, alpha=0.3, label="Integral region")

    ax.axvline(a, linestyle="--")
    ax.axvline(b, linestyle="--")
    ax.set_xlim(xs[0], xs[-1])
    ax.set_ylim(0, max(ys) + 0.1)
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.set_title(title)
    ax.grid(True)
    ax.legend()

    if save_path:
        plt.savefig(save_path, bbox_inches="tight", dpi=150)
    else:
        plt.show()


def run_integration(a=0.0, b=2.0, samples=200000, seed=42, plot=False):
    analytic_val = analytic_integral(a, b)
    mc = monte_carlo_integral(a, b, samples, seed)
    quad_res = try_quad(a, b)

    print("=== Monte Carlo Integration of f(x)=x^2 ===")
    print(f"Analytic value:   {analytic_val:.10f}")
    print(f"MC estimate:      {mc.estimate:.10f} ± {mc.std_error:.10f}")
    print(f"95% CI:           [{mc.ci_low:.10f}, {mc.ci_high:.10f}]")
    if quad_res is not None:
        print(f"SciPy quad:       {quad_res[0]:.10f} (err ~ {quad_res[1]:.2e})")

    if plot:
        title = f"Integral of f(x)=x^2 from {a} to {b}"
        maybe_plot(a, b, title)


if __name__ == "__main__":
    run_integration(samples=100000, seed=1, plot=True)
