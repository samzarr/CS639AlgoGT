"""
    Utility to generate games.
    -- kirthevasank
"""

# NOTE: You do not need to edit this file. Please write all your code in solve_via_lps.py

import random


def gen_coordination_game():
    """ Generate a two player coordination game. """
    Q1 = [[10, 0], [0, 7]]
    Q2 = [[7, 0], [0, 10]]
    return "coordination_game", Q1, Q2

def gen_synthetic_22_game():
    """ Generate a two player coordination game with two actions each. """
    Q1 = [[1, 3], [7, 2]]
    Q2 = [[8, 4], [5, 6]]
    return "synthetic_2_2", Q1, Q2

def gen_random_game(num_actions_player_1, num_actions_player_2):
    """ Generate a game with random payoffs for both players. """
    Q1 = [[round(random.random(), 3) for _ in range(num_actions_player_2)]
          for _  in range(num_actions_player_1)]
    Q2 = [[round(random.random(), 3) for _ in range(num_actions_player_2)]
          for _  in range(num_actions_player_1)]
    return f'random_game_{num_actions_player_1}_{num_actions_player_2}', Q1, Q2

def generate_two_player_games():
    """ Generates two player games. """
    return [
            gen_random_game(4, 5),
            gen_coordination_game(),
            gen_synthetic_22_game(),
            gen_random_game(12, 10),
            ]

