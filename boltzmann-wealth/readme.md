# Boltzmann Wealth Model

A small Mesa-based agent model that demonstrates how simple wealth exchange rules can generate a Boltzmann-like distribution of wealth over time.

## Overview

This project simulates agents moving on a 2D toroidal grid and exchanging wealth with other agents in the same cell. Each agent starts with a fixed amount of wealth and can move to an adjacent cell or give one unit of wealth to a random cellmate.

The model includes:
- `agents.py`: `MoneyAgent` class that moves and gives money.
- `model.py`: `MoneyModel` class that initializes the grid, creates agents, runs steps, and computes the Gini coefficient.
- `app.py`: Solara-based visualization using `SpaceRenderer`, a Gini plot, and a Seaborn heatmap.

## Requirements

Install dependencies from the included `requirements.txt` file:

```bash
pip install -r requirements.txt
```

If you prefer, the core runtime packages include:
- mesa
- solara
- numpy
- seaborn
- matplotlib

The provided `requirements.txt` contains a full environment snapshot for the workspace.

## Running the model

From the `boltzmann-wealth` directory, run:

```bash
solara run app.py
```

This should launch the Solara interface and display:
- the spatial grid with agents,
- a time-series plot of the model's Gini coefficient,
- a heatmap of agent counts per cell.

## Project structure

- `agents.py` — defines agent behavior, movement, and money transfer.
- `model.py` — defines the Mesa model, creates agents, collects data, and computes inequality.
- `app.py` — builds the visualization and dashboard using Solara and Matplotlib.
- `readme.md` — this documentation file.

## Notes

- The grid is toroidal, meaning agents leaving one edge reappear on the opposite edge.
- The model uses a Von Neumann neighborhood for movement.
- Wealth exchange is local: agents can only give money to other agents in the same cell.

## License

Use this project for learning and experimentation. Adjust as needed for your own Mesa simulations.
