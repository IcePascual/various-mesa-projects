import numpy as np
from mesa.discrete_space import CellAgent

import infection
from infection import SUS, EXP, ASY, DEA
from infection import time_in_state, mutate_prob, infect_prob
from infection import states
from infection import trans_mat
from infection import Strain

class PersonAgent(CellAgent):
    """
    Agent representing a person in the infection model. Each agent can be in one of several states (e.g., susceptible, exposed, asymptomatic, etc.) for multiple strains of the virus.

    Attributes
    ----------
    cell : Cell
        The cell the agent is currently occupying.
    max_strains : int
        The maximum number of virus strains that can infect the agent.
    strains : list of Strain
        A list of Strain objects representing the infection state of the agent for each strain.
    strain_count : int
        The number of strains currently infecting the agent.
    """
    def __init__(self, model, cell):
        super().__init__(model)
        self.cell = cell
        self.max_strains = self.model.p.max_strains
        self.strains = [Strain() for _ in range(self.max_strains)]
        self.strain_count = self.model.p.initial_strains

        for i in range(self.strain_count):
            self.strains[i].is_active = True

    def move(self) -> None:
        available = self.cell.neighborhood.select(lambda cell: not cell.is_full)
        if available:
            self.cell = available.select_random_cell()

    def get_exposed(self) -> None:
        for agent in [a for a in self.cell.get_neighborhood(include_center=True).agents if a is not self]:
            # Generate new random float every time so that unfortunate person doesn't
            #   get all the viruses their neighbors have if unfortunate enough.
            # inf_num: infection_number
            # strain: strain
            for inf_num, strain in enumerate(self.strains):
                # check which strains are active in neighbor
                if not agent.strains[inf_num].is_active:
                    continue

                if (strain.state == SUS
                        and agent.strains[inf_num].state == ASY
                        and self.random.random() < infect_prob):

                    strain.state_start_time = self.model.steps
                    strain.state = EXP
                    strain.is_active = True
                    self.strain_count = max(self.strain_count, inf_num + 1)

    def update_strains_state(self) -> None:
        # Check if person can move infection states.
        # Do this by checking if time elapsed since transitioning states is
        #   greater than or equal to time one is supposed to stay in state.
        for strain in self.strains:
            if not strain.is_active:
                continue
            if self.model.steps - strain.state_start_time >= time_in_state[strain.state]:
                new_state = np.random.choice(states, p=trans_mat[strain.state])
                if new_state != strain.state:  # check if moved to new state
                    strain.state_start_time = self.model.steps
                    strain.state = new_state

    def attempt_mutate(self) -> None:
        # If the agent is currently infected by the latest strain
        if (self.strains[self.strain_count - 1].state in infection.MUTATABLE_STATES
                and self.random.random() < mutate_prob
                and self.strain_count < self.max_strains):

            self.strain_count += 1
            self.strains[self.strain_count - 1].is_active = True

            # seed new strain
            self.strains[self.strain_count - 1].state_start_time = self.model.steps
            self.strains[self.strain_count - 1].state = EXP

    def remove_if_dead(self) -> None:
        if self.is_dead:
            self.model.dead_count += 1
            self.remove()

    @property
    def is_dead(self) -> bool:
        return any(strain.state == DEA for strain in self.strains)
