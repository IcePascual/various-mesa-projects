# Various Mesa Projects

A small collection of Mesa-based agent-based modeling demos. This repository contains two standalone interactive projects with Solara dashboards.

## Contents

- `boltzmann-wealth/` — wealth exchange model with Solara-based visualization
- `flu-mutation/` — flu infection and mutation model with Solara dashboard

## Projects

### Boltzmann Wealth Model

Simulates agents moving on a 2D toroidal grid while exchanging wealth locally. The model shows how simple money transfer rules can generate a Boltzmann-like wealth distribution and tracks inequality via the Gini coefficient.

- Location: `boltzmann-wealth/`
- Key files:
  - `agents.py`
  - `model.py`
  - `app.py`
  - `readme.md`
- Run:
  ```bash
  cd boltzmann-wealth
  pip install -r requirements.txt
  solara run app.py
  ```

### Flu Mutation Model

Simulates flu-like infection spread with multiple viral strains and mutation dynamics. Agents move on a grid, expose neighbors, transition through disease states, and may die or recover.

- Location: `flu-mutation/`
- Key files:
  - `agents.py`
  - `infection.py`
  - `model.py`
  - `app.py`
  - `readme.md`
- Run:
  ```bash
  cd flu-mutation
  pip install -r requirements.txt
  solara run app.py
  ```

## Getting Started

1. Install Python dependencies for the model you want to run.
2. Open the corresponding project folder.
3. Run the Solara app with `solara run app.py`.

> Each project includes its own `requirements.txt` with the packages needed for that demo.

## Notes

- The repository uses Mesa for agent-based modeling and Solara for interactive visual dashboards.
- The two subprojects are standalone and can be explored independently.
- Core concepts demonstrated include agent movement, infection dynamics, mutation, wealth exchange, and inequality measurement.
