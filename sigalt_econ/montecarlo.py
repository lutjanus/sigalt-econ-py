"""Monte Carlo model of revenue from a nature-based activity and its exposure to habitat change.

Everything is declared in a YAML file, so the same script works for whale-shark or
manta tours, diving, sport fishing, birdwatching… Parameters are sampled from their
distributions, revenue is computed from formulas you write with those parameters, and
exposure scenarios apply a response function to a change in habitat (e.g. the
proportional change in suitable area from sigalt_sdm.change).

Exposure is a sensitivity index ("revenue that would be at stake if demand responded
like this to habitat change"), not a forecast of losses. Report it that way.

Usage
-----
    python -m sigalt_econ.montecarlo examples/econ_config.yaml [--n 20000] [--out results/econ]

Distributions: fixed (value) | uniform (low, high) | normal (mean, sd[, low, high])
| lognormal (median, gsd) | triangular (low, mode, high) | pert (low, mode, high)
| poisson (mean) | choice (values[, p]).
Formulas may use the parameters, earlier formulas, numpy as np and
min/max/clip/where/exp/log/sqrt.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

SAFE = {"np": np, "min": np.minimum, "max": np.maximum, "clip": np.clip, "where": np.where, "exp": np.exp,
        "log": np.log, "sqrt": np.sqrt, "abs": np.abs, "floor": np.floor, "ceil": np.ceil}


def sample(spec, n, rng):
    if not isinstance(spec, dict):
        return np.full(n, float(spec))
    d = spec.get("dist", "fixed")
    if d == "fixed":
        return np.full(n, float(spec["value"]))
    if d == "uniform":
        return rng.uniform(spec["low"], spec["high"], n)
    if d == "normal":
        x = rng.normal(spec["mean"], spec["sd"], n)
        return np.clip(x, spec.get("low", -np.inf), spec.get("high", np.inf))
    if d == "lognormal":
        return spec["median"] * np.exp(rng.normal(0, np.log(spec["gsd"]), n))
    if d == "triangular":
        return rng.triangular(spec["low"], spec["mode"], spec["high"], n)
    if d == "pert":
        a, m, b = spec["low"], spec["mode"], spec["high"]
        lam = spec.get("lambda", 4)
        al = 1 + lam * (m - a) / (b - a)
        be = 1 + lam * (b - m) / (b - a)
        return a + rng.beta(al, be, n) * (b - a)
    if d == "poisson":
        return rng.poisson(spec["mean"], n).astype(float)
    if d == "choice":
        return rng.choice(np.asarray(spec["values"], float), n, p=spec.get("p"))
    raise ValueError(f"unknown distribution {d}")


def evaluate(formula, env):
    return np.asarray(eval(formula, {"__builtins__": {}}, {**SAFE, **env}), float)  # noqa: S307 (user config)


RESPONSES = {
    # demand multiplier as a function of habitat change h (proportional, e.g. -0.3 = 30 % loss)
    "proportional": lambda h, p: np.clip(1 + p.get("elasticity", 1.0) * h, 0, None),
    "threshold": lambda h, p: np.where(h <= p.get("threshold", -0.5), 1 - p.get("drop", 1.0), 1.0),
    "none": lambda h, p: np.ones_like(h),
}


def run(cfg, n=None, seed=None):
    n = n or cfg.get("n", 10000)
    rng = np.random.default_rng(seed if seed is not None else cfg.get("seed", 42))
    env = {k: sample(v, n, rng) for k, v in (cfg.get("parameters") or {}).items()}
    for k, f in (cfg.get("formulas") or {}).items():
        env[k] = evaluate(f, env)
    target = cfg.get("target", list(cfg["formulas"])[-1])
    results = {"baseline": env[target]}
    for name, sc in (cfg.get("scenarios") or {}).items():
        h = sample(sc["habitat_change"], n, rng)
        mult = RESPONSES[sc.get("response", "proportional")](h, sc)
        env_s = dict(env, demand_multiplier=mult, habitat_change=h)
        for k, f in (sc.get("formulas") or {}).items():  # e.g. caps or shorter seasons
            env_s[k] = evaluate(f, env_s)
        value = evaluate(sc.get("value", f"{target} * demand_multiplier"), env_s)
        results[name] = value
        results[f"{name}_exposure"] = env[target] - value
    draws = pd.DataFrame({**{k: v for k, v in env.items() if np.ndim(v)}, **results})
    q = draws[list(results)].quantile([0.05, 0.25, 0.5, 0.75, 0.95]).T
    q.columns = ["p05", "p25", "median", "p75", "p95"]
    q.insert(0, "mean", draws[list(results)].mean())
    return draws, q


def tornado(draws, target, params):
    """Spearman correlation of each sampled parameter with the target (global sensitivity)."""
    from scipy.stats import spearmanr
    rows = [{"parameter": p, "spearman_rho": spearmanr(draws[p], draws[target])[0]}
            for p in params if draws[p].nunique() > 1]
    return pd.DataFrame(rows).sort_values("spearman_rho", key=np.abs, ascending=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config")
    ap.add_argument("--n", type=int, default=None)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--out", default="results_econ")
    a = ap.parse_args(argv)
    cfg = yaml.safe_load(Path(a.config).read_text())
    draws, q = run(cfg, a.n, a.seed)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    q.to_csv(out / "summary.csv")
    tornado(draws, "baseline", list(cfg.get("parameters") or {})).to_csv(out / "sensitivity.csv", index=False)
    draws.sample(min(len(draws), 5000), random_state=0).to_csv(out / "draws_sample.csv", index=False)
    print(q.round(1).to_string())


if __name__ == "__main__":
    main()
