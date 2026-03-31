"""
    Utility to generate games.
    -- kirthevasank
"""

# NOTE: You do not need to edit this file. Please write all your code in solve_via_lps.py

import random


def gen_rock_paper_scissors_game():
    """ Generate rock paper scissors game. """
    Q = [[0, -1/2, 1/2], [1/2, 0, -1/2], [-1/2, 1/2, 0]]
    return "rock_paper_scissors", Q

def gen_odd_vs_even_game():
    """ Generate odd vs even game from Homework 1. """
    scaling_const = 0.5 / 4 # Ensures that all rewards are bounded by 1/2.
    Q = [[2 * scaling_const, -3 * scaling_const], [-3 * scaling_const, 4 * scaling_const]]
    return "odd_vs_even", Q

def gen_blotto_3_3_game():
    """ Colonel Blotto with 3 soldiers and 3 locations. """
    actions = [(3,0,0),(0,3,0),(0,0,3), (2,1,0),(2,0,1),(1,2,0),(0,2,1),(1,0,2),(0,1,2),(1,1,1)]
    def payoff(a, b):
        score = sum((1 if ai>bi else -1 if ai<bi else 0) for ai,bi in zip(a,b))
        return score / 2
    Q = [[payoff(r,c) for c in actions] for r in actions]
    return 'blotto_3_3', Q

def gen_random_zero_sum_game(num_actions_player_1, num_actions_player_2):
    """ Generate a zero sum game with random payoffs for both players. """
    Q = [[round(random.random(), 3) - 0.5 for _ in range(num_actions_player_2)]
         for _  in range(num_actions_player_1)]
    return f'random_zero_sum_game_{num_actions_player_1}_{num_actions_player_2}', Q

def generate_two_player_zero_sum_games():
    """ Generates two player games. """
    return [
            gen_random_zero_sum_game(3, 4),
            gen_odd_vs_even_game(),
            gen_blotto_3_3_game(),
            gen_random_zero_sum_game(15, 12),
            ]

