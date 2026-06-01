from agents import MoneyAgent

from mesa import Model, DataCollector
from mesa.discrete_space import OrthogonalVonNeumannGrid, CellCollection


class MoneyModel(Model):
    """A model with some number of agents."""

    def __init__(self, n, size, seed=None,capacity=None):
        super().__init__()
        self.num_agents = n
        dim = (size, size)
        self.grid = OrthogonalVonNeumannGrid(dim,torus=True,random=self.random,capacity=capacity)

        for _ in range(self.num_agents):
            MoneyAgent(model=self, cell=self.select_random_cell_with_capacity())

        self.datacollector = DataCollector(
            model_reporters={"Gini": self.compute_gini}, agent_reporters={"Wealth": "wealth"}
        )

    def step(self):
        """Advance the model by one step."""
        # This function psuedo-randomly reorders the list of agent objects and
        # then iterates through calling the function passed in as the parameter
        self.datacollector.collect(self)
        self.agents.shuffle_do("move")
        self.agents.do("give_money")

    @property
    def cells_with_capacity(self) -> CellCollection[T]:
        return self.grid.all_cells.select(lambda cell: not cell.is_full)

    def select_random_cell_with_capacity(self):
        return self.random.choice(list(self.cells_with_capacity))

    def compute_gini(self):
        agent_wealths = [agent.wealth for agent in self.agents]
        x = sorted(agent_wealths)
        n = self.num_agents
        B = sum(xi * (n - i) for i, xi in enumerate(x)) / (n * sum(x))
        return 1 + (1 / n) - 2 * B