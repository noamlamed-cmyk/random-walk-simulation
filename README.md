# Random Walk Simulation & Statistics

A configurable Monte Carlo simulator for 2D random walks, written in Python with NumPy and Matplotlib. It runs many simulations of different walk types, optionally with obstacles and "teleport gates", and computes and plots statistics across all runs.

![Average distance from the axes for a walk with a preferred direction](docs/example_plot.png)

*100 simulations × 500 steps of a walk biased toward "up": the distance from the x-axis grows linearly, while the horizontal position stays near 0.*

## Features

**Walk types**
- `continues_direction_unit_range` – a uniformly random direction, step length 1
- `continues_direction_random_range` – a random direction and a random step length
- `discrete_direction_unit_range` – one of the 4 cardinal directions
- `discrete_direction_non_uniform_probability` – cardinal directions with a configurable bias toward `up` / `down` / `left` / `right` / `axis origin`

**Environment**
- Obstacles on the x or y axis that block movement
- "Cursed gates": landing on, or crossing, given points or lines teleports the walker elsewhere

**Statistics** (averaged over all simulations, for every step 1…n)
- Average distance from the starting point
- Average distance from the x- and y-axes
- Average number of y-axis crossings
- Average number of steps needed to leave a radius of 10

The results are saved as a plot (`.png`) or a text file. Individual walk paths can also be drawn with `turtle`.

## Usage

```bash
pip install -r requirements.txt
python main.py config.txt
```

All parameters are set in a JSON configuration file. See [`config.txt`](config.txt) for an example and [`config_description.txt`](config_description.txt) for the full reference.

```json
{
    "num_simulations": 100,
    "num_steps_in_simulation": 500,
    "walk_func": "discrete_direction_non_uniform_probability",
    "preferred_direction": "up",
    "priority_level": 14,
    "statistic_func": "get_average_distance_from_axes_after_n_steps",
    "file_name": "project1",
    "printer": "no"
}
```

## Tests

```bash
pytest
```

The unit tests check every walk function, the obstacle functions and the gate logic.

## Project structure

| File | Description |
|---|---|
| `random_walk.py` | Walk functions, obstacles, gates, and `simulate_m_times` |
| `statistic_of_random_walk.py` | The `Statistics` class: computes and plots the metrics |
| `main.py` | CLI: loads and validates the config, then runs the simulation |
| `printer.py` | Draws a single walk with `turtle` |
| `test_random_walk.py` | pytest test suite |

Final project of the Python programming course.
