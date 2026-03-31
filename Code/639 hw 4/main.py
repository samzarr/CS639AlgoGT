"""
    Algorithmic Game Theory and Learning
    Programming assignment: Computing NE in zero sum games
    -- kirthevasank
"""

# NOTE: You do *not* need to edit this file. Please write all your code in
# solve_zero_sum_games.py.

import random
import time
import numpy as np
# Local imports
from gen_zero_sum_games import generate_two_player_zero_sum_games
# from solve_zero_sum_games_soln import compute_tpzsg_ne_via_lp, \
from solve_zero_sum_games import compute_tpzsg_ne_via_lp, \
                                 compute_tpzsg_approx_ne_via_nrd


def compute_max_util_gain_from_deviating(Q, strat_1, strat_2):
    """ Given strategies strat_1, strat_2 for two players, computes how far away from a NE
        the strategies are.
    """
    Q = np.array(Q)
    strat_1 = np.array(strat_1)
    strat_2 = np.array(strat_2)
    value = strat_1.transpose().dot(Q.dot(strat_2))
    p1_deviation_benefit = max(Q.dot(strat_2) - value)
    p2_deviation_benefit = max(value - Q.transpose().dot(strat_1))
    return max(p1_deviation_benefit, p2_deviation_benefit)
    

def main():
    """ Main function. """
    random.seed(1325476980) # Do not change this!
    games =  generate_two_player_zero_sum_games()
    for game_idx, game in enumerate(games):
        Q = game[1]
        num_player_1_actions = len(Q)
        num_player_2_actions = len(Q[0])
        print(f'Game {game_idx+1}: {game[0]} (m={num_player_1_actions}, n={num_player_2_actions})')
        # Uncomment the lines below to print out the utility matrix if you wish to use
        # another programming language. ----------------------------------------------
        # print(f'Player 1 utility matrix: {Q}')
        # NE via LPs -----------------------------------------------------------------
        print(f'    - Computing NE via LP')
        start = time.perf_counter()
        player_1_ne_strategy, player_2_ne_strategy = compute_tpzsg_ne_via_lp(Q)
        elapsed_time = time.perf_counter() - start
        print(f'        - Player 1 NE strategy: {player_1_ne_strategy}')
        print(f'        - Player 2 NE strategy: {player_2_ne_strategy}')
        print(f'        - Time taken: {elapsed_time:.4f}s')

        eps = 5e-3
        print(f'    - Computing an {eps}-approxiate NE via no-regret dynamics')
        start = time.perf_counter()
        player_1_approx_ne_strategy, player_2_approx_ne_strategy = \
            compute_tpzsg_approx_ne_via_nrd(Q, eps)
        elapsed_time = time.perf_counter() - start
        max_gain_from_dev = compute_max_util_gain_from_deviating(
            Q, player_1_approx_ne_strategy, player_2_approx_ne_strategy)
        max_gain_smaller_than_eps = 'Yes' if max_gain_from_dev <= eps else 'No'
        print(f'        - Player 1 approx NE strategy: {player_1_approx_ne_strategy}')
        print(f'        - Player 2 approx NE strategy: {player_2_approx_ne_strategy}')
        print(f'        - Approximation to NE: {max_gain_from_dev}.' +
              f'   Is smaller than {eps}? {max_gain_smaller_than_eps}. ')
        print(f'        - Time taken: {elapsed_time:.4f}s')

        print()
        


if __name__ == '__main__':
    main()

