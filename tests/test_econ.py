from pathlib import Path

import pytest
import yaml

from sigalt_econ import montecarlo

EX = Path(__file__).parents[1] / "examples"


def test_montecarlo_example():
    cfg = yaml.safe_load((EX / "econ_config.yaml").read_text())
    draws, q = montecarlo.run(cfg, n=5000)
    vd = draws.boats * draws.trips_per_boat * draws.tourists_per_trip
    assert (draws.visitors_day <= 2000 + 1e-9).all() and (vd > 2000).any()  # cap applied
    assert q.loc["shorter_season_exposure", "median"] == pytest.approx(0.2 * q.loc["baseline", "median"], rel=0.02)
    assert q.loc["ssp126_proportional", "median"] < q.loc["baseline", "median"]
    t = montecarlo.tornado(draws, "baseline", list(cfg["parameters"]))
    assert "season_days" not in set(t.parameter)  # fixed parameters are skipped
