from dataclasses import dataclass
import numpy as np


states = list(range(8))

SUS = 0  # Susceptible
EXP = 1  # Exposed
ASY = 2  # Asymptomatic
SER = 3  # Serious
CRI = 4  # Critical
REC = 5  # Recovered
IMM = 6  # Immune
DEA = 7  # Dead

MUTATABLE_STATES = {ASY, SER, CRI}
# for aggregate plots
state_rank = [IMM, REC, SUS, EXP, ASY, SER, CRI, DEA]
state_rank_map = {val: i for i, val in enumerate(state_rank)}

state_names = {
    SUS: "Susceptible",
    EXP: "Exposed",
    ASY: "Asymptomatic",
    SER: "Serious",
    CRI: "Critical",
    REC: "Recovered",
    IMM: "Immune",
    DEA: "Dead"
}

state_names_short = {
    SUS: "SUS",
    EXP: "EXP",
    ASY: "ASY",
    SER: "SER",
    CRI: "CRI",
    REC: "REC",
    IMM: "IMM",
    DEA: "DEA"
}

name_converter = np.vectorize(lambda x: state_names_short.get(x, "N/A"))

time_in_state = {
    SUS: 0,
    EXP: 5,
    ASY: 14,
    SER: 8,
    CRI: 10,
    REC: 94,
    IMM: 0,
    DEA: 0
}

# probabilities
mutate_prob = 0.05
infect_prob = 0.18
trans_mat = np.array([
#  SUS   EXP   ASY   SER   CRI   REC   IMM   DEA
  [1.00, 0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0 ],  # SUS (moving to exposed is dependent on a diff thing)
  [0.0,  0.0,  0.80, 0.20, 0.0,  0.0,  0.0,  0.0 ],  # EXP
  [0.0,  0.0,  0.0,  0.06, 0.0,  0.94, 0.0,  0.0 ],  # ASY
  [0.0,  0.0,  0.0,  0.0,  0.05, 0.95, 0.0,  0.0 ],  # SER
  [0.0,  0.0,  0.0,  0.0,  0.0,  0.50, 0.0,  0.50],  # CRI
  [0.01, 0.0,  0.0,  0.0,  0.0,  0.0,  0.99, 0.0 ],  # REC
  [0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  1.00, 0.0 ],  # IMM
  [0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  0.0,  1.00]   # DEA
])


@dataclass
class InfectionParams:
    """
    Parameters for the infection model.

    Attributes
    ----------
    start_count : int
        The number of agents to initially infect at the start of the simulation.
    initial_strains : int
        The number of strains to initially infect each selected agent with.
    max_strains : int
        The maximum number of strains that can infect an agent simultaneously.
    """
    start_count: int = 5
    initial_strains: int = 1
    max_strains: int = 3


@dataclass
class Strain:
    """
    Represents the infection state of an agent for a particular strain of the virus.

    Attributes
    ----------
    state : int
        The current state of the agent for this strain (e.g., SUS, EXP, ASY, etc.).
    is_active : bool
        Whether this strain is currently active in the agent (i.e., the agent is infected with this strain).
    state_start_time : int
        The time step at which the agent transitioned into the current state for this strain.
    """
    state: int = SUS
    is_active: bool = False
    state_start_time: int = 0
