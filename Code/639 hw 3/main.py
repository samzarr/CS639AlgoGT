"""
    Algorithmic Game Theory and Learning
    Programming assignment: Solving games via LPs
    -- kirthevasank
"""

# NOTE: You do *not* need to edit this file. Please write all your code in solve_via_lps.py

import random
from gen_games import generate_two_player_games
# from solve_via_lps_soln import compute_optimal_social_welfare, \
from solve_via_lps import compute_optimal_social_welfare, \
                          compute_optimal_egal_welfare, \
                          compute_two_player_safe_strategies_via_lp, \
                          compute_two_player_social_welfare_maximzing_cce_via_lp, \
                          compute_two_player_social_welfare_maximzing_ce_via_lp, \
                          compute_two_player_egal_welfare_maximzing_cce_via_lp, \
                          compute_two_player_egal_welfare_maximzing_ce_via_lp


def main():
    """ Main function. """
    random.seed(2143658709) # Do note change this!
    games =  generate_two_player_games()
    for game_idx, game in enumerate(games):
        Q1 = game[1]
        Q2 = game[2]
        num_player_1_actions = len(Q1)
        num_player_2_actions = len(Q1[0])
        print(f'Game {game_idx+1}: {game[0]} (m={num_player_1_actions}, n={num_player_2_actions})')
        # Uncomment the lines below to print out utility matrices if you wish to use
        # another programming language. --------------------------------------------
        # print(f'Player 1 utility matrix: {Q1}')
        # print(f'Player 2 utility matrix: {Q2}')
        # Safe strategies ----------------------------------------------------------------
        print('  * Computing safe strategies')
        player_1_safe_strategy, player_2_safe_strategy = \
            compute_two_player_safe_strategies_via_lp(Q1, Q2)
        print(f'      - Player 1 safe strategis: {player_1_safe_strategy}')
        print(f'      - Player 2 safe strategis: {player_2_safe_strategy}')

        # Compute the optimal social and egalitarian welfares ---------------------------
        print('  * Computing optimal social and egalitarian welfare')
        opt_social_welfare = compute_optimal_social_welfare(Q1, Q2)
        opt_egal_welfare = compute_optimal_egal_welfare(Q1, Q2)
        print(f'      - Optimal social welfare : {opt_social_welfare}')
        print(f'      - Optimal egalitarian welfare : {opt_egal_welfare}')

        # Maximizing social welfare in CEs -----------------------------------------------
        print('  * Computing a correlated equilibrium to maximize social welfare')
        ce_opt_soc_wel_val, ce_opt_soc_wel = \
            compute_two_player_social_welfare_maximzing_ce_via_lp(Q1, Q2)
        print(f'      - Optimal social welfare at a CE: {ce_opt_soc_wel_val}')
        print(f'      - PoS_CE_SW = {opt_social_welfare/ce_opt_soc_wel_val}')
        print(f'      - CE: [ [{ce_opt_soc_wel[0][0]}, {ce_opt_soc_wel[0][1]}, ...],' +
              f'  [{ce_opt_soc_wel[1][0]}, {ce_opt_soc_wel[1][1]}, ...],  ...]')

        # Maximizing social welfare in CCEs ----------------------------------------------
        print('  * Computing a coarse correlated equilibrium to maximize social welfare')
        cce_opt_soc_wel_val, cce_opt_soc_wel = \
            compute_two_player_social_welfare_maximzing_cce_via_lp(Q1, Q2)
        print(f'      - Optimal social welfare at a CCE: {cce_opt_soc_wel_val}')
        print(f'      - PoS_CCE_SW = {opt_social_welfare/cce_opt_soc_wel_val}')
        print(f'      - CCE: [ [{cce_opt_soc_wel[0][0]}, {cce_opt_soc_wel[0][1]}, ...],' +
              f'  [{cce_opt_soc_wel[1][0]}, {cce_opt_soc_wel[1][1]}, ...]  ...]')

        # Maximizing egalitarian welfare in CEs -----------------------------------------
        print('  * Computing a correlated equilibrium to maximize egalitarian welfare')
        ce_opt_egal_wel_val, ce_opt_egal_wel = \
            compute_two_player_egal_welfare_maximzing_ce_via_lp(Q1, Q2)
        print(f'      - Optimal egal welfare at a CE: {ce_opt_egal_wel_val}')
        print(f'      - PoS_CE_EW: {opt_egal_welfare/ce_opt_egal_wel_val}')
        print(f'      - CE: [ [{ce_opt_egal_wel[0][0]}, {ce_opt_egal_wel[0][1]}, ...],' +
              f'  [{ce_opt_egal_wel[1][0]}, {ce_opt_egal_wel[1][1]}, ...]  ...]')

        # Maximizing egalitarian welfare in CCEs -----------------------------------------
        print('  * Computing a coarse correlated equilibrium to maximize egalitarian welfare')
        cce_opt_egal_wel_val, cce_opt_egal_wel = \
            compute_two_player_egal_welfare_maximzing_cce_via_lp(Q1, Q2)
        print(f'      - Optimal egal welfare at a CCE: {cce_opt_egal_wel_val}')
        print(f'      - PoS_CCE_EW: {opt_egal_welfare/cce_opt_egal_wel_val}')
        print(f'      - CCE: [ [{cce_opt_egal_wel[0][0]}, {cce_opt_egal_wel[0][1]}, ...],' +
              f'  [{cce_opt_egal_wel[1][0]}, {cce_opt_egal_wel[1][1]}, ...]  ...]')

        print()


if __name__ == '__main__':
    main()

