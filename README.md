# sigalt-econ-py

*[Leer en español](README.es.md)* · R version: [sigalt-econ-r](https://github.com/lutjanus/sigalt-econ-r)

**Monte Carlo models of nature-based revenue and its exposure to habitat change**

Declare parameters as probability distributions and revenue as formulas in a YAML file, then add exposure scenarios that apply a demand response (proportional, threshold, none, or custom formulas such as caps or shorter seasons) to a change in habitat. Outputs quantiles and a global sensitivity ranking. Exposure is a sensitivity index, not a loss forecast.

## Installation

```bash
git clone https://github.com/lutjanus/sigalt-econ-py.git
cd sigalt-econ-py
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e .
```

## Usage

```bash
python -m sigalt_econ.montecarlo examples/econ_config.yaml --n 20000 --out results/econ
```

Every command shows all its options with `--help`.

## Notes

- The R version does the same calculations; on identical inputs both give the same numbers (random steps match in distribution, not draw by draw).
- Every parameter should come from a cited source; keep a table of parameter, distribution and source in the paper.
- Report exposure as a sensitivity index under the assumed response, not as a forecast of losses.

## Tests

```bash
pip install -e ".[dev]"
pytest -q   # synthetic data only
```

## Related repositories

[computer vision](https://github.com/lutjanus/sigalt-vision-py), [species distribution](https://github.com/lutjanus/sigalt-sdm-py) · [R](https://github.com/lutjanus/sigalt-sdm-r), [niche](https://github.com/lutjanus/sigalt-niche-py) · [R](https://github.com/lutjanus/sigalt-niche-r), [habitats](https://github.com/lutjanus/sigalt-habitats-py) · [R](https://github.com/lutjanus/sigalt-habitats-r), [3D meshes](https://github.com/lutjanus/sigalt-mesh3d-py) · [R](https://github.com/lutjanus/sigalt-mesh3d-r), [statistics](https://github.com/lutjanus/sigalt-stats-py) · [R](https://github.com/lutjanus/sigalt-stats-r)

## Citation and licence

MIT licence. Cite this software as in [CITATION.cff](CITATION.cff) (add the Zenodo DOI after the first release), together with the methods you used: Vose (2008) for Monte Carlo risk analysis.
