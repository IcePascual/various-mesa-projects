from mesa.discrete_space import CellAgent


class MoneyAgent(CellAgent):
    """An agent with fixed initial wealth."""

    def __init__(self, model, cell):
        # Pass the parameters to the parent class.
        super().__init__(model)
        # Create the agent's variable and set the initial values.
        self.wealth = 1
        # Instantiate agent with coordinate (x,y)
        self.cell = cell

    def move(self):
        next_cell = self.cell.neighborhood.select(lambda cell: not cell.is_full).select_random_cell()
        if next_cell:
            self.cell = next_cell

    def give_money(self):
        cellmates = [a for a in self.cell.agents if a is not self]
        # Verify agent has some wealth
        if self.wealth > 0 and cellmates:
            other_agent = self.random.choice(cellmates)
            other_agent.wealth += 1
            self.wealth -= 1