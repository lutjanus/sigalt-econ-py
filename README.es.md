# sigalt-econ-py

*[Read in English](README.md)* · Versión en R: [sigalt-econ-r](https://github.com/lutjanus/sigalt-econ-r)

**Modelos Monte Carlo de ingresos por actividades basadas en la naturaleza y su exposición al cambio de hábitat**

Declara los parámetros como distribuciones de probabilidad y el ingreso como fórmulas en un YAML, y agrega escenarios de exposición que aplican una respuesta de la demanda (proporcional, umbral, ninguna o fórmulas propias como topes o temporadas más cortas) a un cambio en el hábitat. Entrega cuantiles y un orden de sensibilidad global. La exposición es un índice de sensibilidad, no un pronóstico de pérdidas.

## Instalación

```bash
git clone https://github.com/lutjanus/sigalt-econ-py.git
cd sigalt-econ-py
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -e .
```

## Uso

```bash
python -m sigalt_econ.montecarlo examples/econ_config.yaml --n 20000 --out results/econ
```

Cada comando muestra todas sus opciones con `--help`.

## Notas

- La versión en R hace los mismos cálculos; con los mismos datos ambas dan las mismas cifras (los pasos aleatorios coinciden en distribución, no valor por valor).
- Cada parámetro debe venir de una fuente citada; incluye en el artículo una tabla de parámetro, distribución y fuente.
- Reporta la exposición como un índice de sensibilidad bajo la respuesta supuesta, no como pronóstico de pérdidas.

## Pruebas

```bash
pip install -e ".[dev]"
pytest -q   # solo datos sintéticos
```

## Repositorios relacionados

[visión](https://github.com/lutjanus/sigalt-vision-py), [distribución de especies](https://github.com/lutjanus/sigalt-sdm-py) · [R](https://github.com/lutjanus/sigalt-sdm-r), [nicho](https://github.com/lutjanus/sigalt-niche-py) · [R](https://github.com/lutjanus/sigalt-niche-r), [hábitats](https://github.com/lutjanus/sigalt-habitats-py) · [R](https://github.com/lutjanus/sigalt-habitats-r), [mallas 3D](https://github.com/lutjanus/sigalt-mesh3d-py) · [R](https://github.com/lutjanus/sigalt-mesh3d-r), [estadística](https://github.com/lutjanus/sigalt-stats-py) · [R](https://github.com/lutjanus/sigalt-stats-r)

## Cita y licencia

Licencia MIT. Cita este software como indica [CITATION.cff](CITATION.cff) (agrega el DOI de Zenodo después de la primera versión), junto con los métodos que usaste: Vose (2008) for Monte Carlo risk analysis.
