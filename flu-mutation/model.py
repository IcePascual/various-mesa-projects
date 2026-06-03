from mesa import DataCollector, Model
from mesa.discrete_space import OrthogonalVonNeumannGrid, CellCollection, Cell

from infection import ASY
from infection import InfectionParams
from agents import PersonAgent


class InfectionModel(Model):
    def __init__(self, n=100, size=20, p=InfectionParams(), capacity=1):
        super().__init__()

        self.grid = OrthogonalVonNeumannGrid(
            dimensions=(size, size),
            torus=False,
            random=self.random,
            capacity=capacity
        )
        self.p = p
        self.num_agents = n
        self.dead_count = 0
        self.datacollector = DataCollector(
            model_reporters={
                "Strain 1 Count": InfectionStats.collect_strain1_count,
                "Strain 2 Count": InfectionStats.collect_strain2_count,
                "Strain 3 Count": InfectionStats.collect_strain3_count,
                "Dead Count": InfectionStats.collect_dead_count
            }
        )
        # make agents given pop_size in param
        for _ in range(n):
            PersonAgent(
                model=self,
                cell=self.select_random_cell_with_capacity()
            )

        self.schedule_event(self.start_infection, at=0)

    def start_infection(self) -> None:
        '''
        Select and infect agents who will start the pandemic
        '''
        selected = self.random.sample(self.agents.to_list(), k=self.p.start_count)
        for agent in selected:
            for inf_num in range(self.p.initial_strains):
                agent.strains[inf_num].state = ASY
                agent.strains[inf_num].state_start_time = self.steps

    def step(self) -> None:
        self.datacollector.collect(self)
        self.agents.shuffle_do("move")
        self.agents.shuffle_do("get_exposed")
        self.agents.shuffle_do("update_strains_state")
        self.agents.shuffle_do("attempt_mutate")
        self.agents.shuffle_do("remove_if_dead")

    @property
    def cells_with_capacity(self) -> CellCollection:
        return self.grid.all_cells.select(lambda cell: not cell.is_full)

    def select_random_cell_with_capacity(self) -> Cell:
        available_cells = list(self.cells_with_capacity)
        if not available_cells:
            raise RuntimeError("No cells with capacity available")
        return self.random.choice(available_cells)


class InfectionStats:
    '''
    Class to collect data on the infection model.
    '''
    def collect_strain1_count(model) -> None:
        strain1_count = sum(agent.strains[0].is_active for agent in model.agents)
        return strain1_count

    def collect_strain2_count(model) -> None:
        strain2_count = sum(agent.strains[1].is_active for agent in model.agents)
        return strain2_count

    def collect_strain3_count(model) -> None:
        strain3_count = sum(agent.strains[2].is_active for agent in model.agents)
        return strain3_count

    def collect_dead_count(model) -> None:
        return model.dead_count
