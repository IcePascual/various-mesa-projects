import solara
import numpy as np
import seaborn as sns

from matplotlib.colors import ListedColormap
from matplotlib.figure import Figure

from mesa.visualization import SolaraViz, SpaceRenderer, make_plot_component
from mesa.visualization.components import AgentPortrayalStyle
from mesa.visualization.utils import update_counter

import infection
from model import InfectionModel


def agent_portrayal(agent):
    portrayal = AgentPortrayalStyle(color="tab:orange", size=100, marker="^")
    return portrayal


model_params = {
    "n": {
        "type": "SliderInt",
        "value": 200,
        "label": "Number of agents:",
        "min": 10,
        "max": 400,
        "step": 2,
    },
    "size": {
        "type": "SliderInt",
        "value": 20,
        "label": "Width and Height:",
        "min": 10,
        "max": 100,
        "step": 1,
    },
    "capacity": {
        "type": "SliderInt",
        "value": 1,
        "label": "Maximum agents per cell:",
        "min": 1,
        "max": 20,
        "step": 1,
    }
}

# Create initial model instance
infection_model = InfectionModel(
    n=model_params["n"]["value"],
    size=model_params["size"]["value"],
    capacity=model_params["capacity"]["value"]
)

renderer = SpaceRenderer(model=infection_model, backend="matplotlib")
renderer.setup_structure(lw=2, ls="solid", color="black", alpha=0.1)
renderer.setup_agents(agent_portrayal)
renderer.render()


def post_process(ax):
    """Customize the matplotlib axes after rendering."""
    ax.set_title("Infection Model")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.5)
    ax.set_aspect("equal", adjustable="box")


renderer.post_process = post_process


@solara.component
def AgentHeatmap(model):
    update_counter.get()
    agent_counts = np.zeros((model.grid.width, model.grid.height))

    for cell in model.grid.all_cells:
        agent_counts[cell.coordinate] = len(cell.agents)

    fig = Figure()
    ax = fig.subplots()
    sns.heatmap(
        agent_counts,
        cmap="viridis",
        annot=model.grid.width <= 20,
        cbar=False,
        square=True,
        ax=ax
    )
    ax.set_title("Agent Heatmap")
    ax.set(xticklabels=[], yticklabels=[])
    solara.FigureMatplotlib(fig)


@solara.component
def Strain1Heatmap(model):
    strain_num = 0  # Change this to 1 or 2 for other strains
    update_counter.get()
    fig = Figure(figsize=(4, 4))
    ax = fig.subplots()
    grid = np.zeros((model.grid.width, model.grid.height))
    cmap = ListedColormap(['gray', '#6ab187', '#86a366', '#a29545', '#be7723', '#d95f02', '#7b2d8b', 'blue'])

    for cell in model.grid.all_cells:
        if cell.agents:
            grid[cell.coordinate] = cell.agents[0].strains[strain_num].state
        else:
            grid[cell.coordinate] = -1  # No agents in this cell

    if model.grid.width < 15:
        labels = infection.name_converter(grid)
        fmt = ""
    else:
        labels = False
        fmt = None

    sns.heatmap(
        grid,
        cmap=cmap,
        annot=labels,
        vmin=-1,
        vmax=7,
        fmt=fmt,
        cbar=False,
        square=True,
        ax=ax
    )

    ax.set_title(f"Strain {strain_num + 1} State Heatmap")
    ax.set(xticklabels=[], yticklabels=[])

    solara.FigureMatplotlib(fig)


@solara.component
def Strain2Heatmap(model):
    strain_num = 1  # Change this to 1 or 2 for other strains
    update_counter.get()
    fig = Figure(figsize=(4, 4))
    ax = fig.subplots()
    grid = np.zeros((model.grid.width, model.grid.height))
    cmap = ListedColormap(['gray', '#6ab187', '#86a366', '#a29545', '#be7723', '#d95f02', '#7b2d8b', 'blue'])

    for cell in model.grid.all_cells:
        if cell.agents:
            grid[cell.coordinate] = cell.agents[0].strains[strain_num].state
        else:
            grid[cell.coordinate] = -1  # No agents in this cell

    if model.grid.width < 15:
        labels = infection.name_converter(grid)
        fmt = ""
    else:
        labels = False
        fmt = None

    sns.heatmap(
        grid,
        cmap=cmap,
        annot=labels,
        vmin=-1,
        vmax=7,
        fmt=fmt,
        cbar=False,
        square=True,
        ax=ax
    )

    ax.set_title(f"Strain {strain_num + 1} State Heatmap")
    ax.set(xticklabels=[], yticklabels=[])

    solara.FigureMatplotlib(fig)


@solara.component
def Strain3Heatmap(model):
    strain_num = 2  # Change this to 1 or 2 for other strains
    update_counter.get()
    fig = Figure(figsize=(4, 4))
    ax = fig.subplots()
    grid = np.zeros((model.grid.width, model.grid.height))
    cmap = ListedColormap(['gray', '#6ab187', '#86a366', '#a29545', '#be7723', '#d95f02', '#7b2d8b', 'blue'])

    for cell in model.grid.all_cells:
        if cell.agents:
            grid[cell.coordinate] = cell.agents[0].strains[strain_num].state
        else:
            grid[cell.coordinate] = -1  # No agents in this cell

    if model.grid.width < 15:
        labels = infection.name_converter(grid)
        fmt = ""
    else:
        labels = False
        fmt = None

    sns.heatmap(
        grid,
        cmap=cmap,
        annot=labels,
        vmin=-1,
        vmax=7,
        fmt=fmt,
        cbar=False,
        square=True,
        ax=ax
    )

    ax.set_title(f"Strain {strain_num + 1} State Heatmap")
    ax.set(xticklabels=[], yticklabels=[])

    solara.FigureMatplotlib(fig)


@solara.component
def StrainHeatmaps(model):
    with solara.Columns(widths=[1,1,1],style={"width": "100%"}):
        Strain1Heatmap(model)
        Strain2Heatmap(model)
        Strain3Heatmap(model)


DeathPlot = make_plot_component("Dead Count")


page = SolaraViz(
    infection_model,
    renderer,
    components=[
        (AgentHeatmap, 0),
        DeathPlot,
        (StrainHeatmaps, 1)
    ],
    model_params=model_params,
    name="Infection Model",
)