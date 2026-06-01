from model import MoneyModel

import solara
import numpy as np
import seaborn as sns

from matplotlib.figure import Figure

from mesa.visualization import SolaraViz, SpaceRenderer, make_plot_component
from mesa.visualization.components import AgentPortrayalStyle
from mesa.visualization.utils import update_counter


def agent_portrayal(agent):
    portrayal = AgentPortrayalStyle(color="tab:orange", size=200, marker="^")
    if agent.wealth > 0:
        portrayal.update(
            ("color", "tab:blue"),
            ("size", 100)
        )
    return portrayal


model_params = {
    "n": {
        "type": "SliderInt",
        "value": 50,
        "label": "Number of agents:",
        "min": 10,
        "max": 100,
        "step": 1,
    },
    "size": {
        "type": "SliderInt",
        "value": 10,
        "label": "Width and Height:",
        "min": 10,
        "max": 100,
        "step": 1,
    },
    "capacity": {
        "type": "SliderInt",
        "value": 5,
        "label": "Maximum agents per cell:",
        "min": 1,
        "max": 20,
        "step": 1,
    }
}

# Create initial model instance
money_model = MoneyModel(n=50, size=10)  # keyword arguments

renderer = SpaceRenderer(model=money_model, backend="matplotlib")
renderer.setup_structure(lw=2, ls="solid", color="black", alpha=0.1)
renderer.setup_agents(agent_portrayal)
renderer.render()


def post_process(ax):
    """Customize the matplotlib axes after rendering."""
    ax.set_title("Boltzmann Wealth Model")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.5)
    ax.set_aspect("equal", adjustable="box")


renderer.post_process = post_process


def post_process_lines(ax):
    """Customize the matplotlib axes for the Gini line plot."""
    ax.set_title("Gini Coefficient Over Time")
    ax.set_xlabel("Time Step")
    ax.set_ylabel("Gini Coefficient")
    ax.grid(True, which="both", linestyle="--", linewidth=0.5, alpha=0.5)
    ax.set_aspect("auto")


GiniPlot = make_plot_component("Gini", post_process=post_process_lines, page=1)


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
        annot=True,
        cbar=False,
        square=True,
        ax=ax
    )
    ax.set_title("Agent Heatmap")
    ax.set(xticklabels=[], yticklabels=[])
    solara.FigureMatplotlib(fig)



page = SolaraViz(
    money_model,
    renderer,
    components=[GiniPlot, (AgentHeatmap, 1)],
    model_params=model_params,
    name="Boltzmann Wealth Model",
)