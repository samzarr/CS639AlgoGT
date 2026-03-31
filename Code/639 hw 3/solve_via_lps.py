"""
    Utilities to compute safe strategies and equilibria via LPs.
"""

import numpy as np
from scipy.optimize import linprog


def compute_two_player_safe_strategies_via_lp(Q1, Q2):
    """ Given utility matries Q1, Q2 for both players, compute the safe strategies.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    def helper(Q1, Q2):

        num_player_1_actions = len(Q1)
        num_player_2_actions = len(Q1[0])
        player_1_safe_strategy = [1] * num_player_1_actions
        # Objective (z)
        c = [0] * num_player_1_actions + [-1]

        # Constraints
        # sum(x_i * Q1[i][j]) >= z for all n j
        A_ub = []
        b_ub = []
        for j in range(num_player_2_actions):
            A_ub.append([-Q1[i][j] for i in range(num_player_1_actions)] + [1])
            b_ub.append(0)

        # sum(x_i) for all n i = 1
        A_eq = [[1] * num_player_1_actions + [0]]
        b_eq = [1]

        # Variable bounds (x >= 0, z unrestricted)
        b = [(0, None) for i in range(num_player_1_actions)] + [(None, None)]

        res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')
        
        player_1_safe_strategy = res.x[:num_player_1_actions]
        return player_1_safe_strategy
    Q2_T = [[Q2[i][j] for i in range(len(Q2))] for j in range(len(Q2[0]))]
    return helper(Q1,Q2), helper(Q2_T,Q1)


def compute_optimal_social_welfare(Q1, Q2):
    """ Computes the optimal social welfare among all possible *joint* distributions. """
    opt_social_welfare = Q1[0][0] + Q2[0][0]
    for i in range(len(Q1)):
        for j in range(len(Q1[0])):
            opt_social_welfare = max(opt_social_welfare, Q1[i][j] + Q2[i][j])

    return opt_social_welfare


def compute_optimal_egal_welfare(Q1, Q2):
    """ Computes the optimal egalitarian welfare among all possible *joint*
        distributions. """
    opt_egal_welfare = min(Q1[0][0],Q2[0][0])
    num_player_1_actions = len(Q1)
    num_player_2_actions = len(Q1[0])
    numvars = num_player_1_actions * num_player_2_actions + 1
    # Objective (z)
    c = [0] * numvars
    c[numvars-1] = -1

    # Constraints
    # sum_{i,j}(x_ij * Q1[i][j]) >= v
    # sum_{i,j}(x_ij * Q2[i][j]) >= v
    temp1 = []
    temp2 = []
    for i in range(num_player_1_actions):
        for j in range(num_player_2_actions):
            temp1.append(-Q1[i][j])
            temp2.append(-Q2[i][j])
    temp1.append(1)
    temp2.append(1)
    A_ub = [temp1, temp2]
    b_ub = [0, 0]

    # sum_{i,j}(x_ij) = 1
    A_eq = [[1] * (numvars - 1) + [0]]
    b_eq = [1]

    # Variable bounds (x_ij >= 0, v unrestricted)
    b = [(0, None) for i in range(numvars - 1)] + [(None, None)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')
    
    opt_egal_welfare = res.x[numvars-1]
    return opt_egal_welfare


def compute_two_player_social_welfare_maximzing_ce_via_lp(Q1, Q2):
    """ Given utility matries Q1, Q2 for both players, compute the social welfare
        maximizing CE via linear programming.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    num_player_1_actions = len(Q1)
    num_player_2_actions = len(Q1[0])
    numvars = num_player_1_actions * num_player_2_actions
    # Objective: maximize sum s_ij * (Q1[i][j] + Q2[i][j])
    c = [0] * numvars
    for i in range(num_player_1_actions):
        for j in range(num_player_2_actions):
            c[i * num_player_2_actions + j] = -(Q1[i][j] + Q2[i][j])

    # CE constraints
    A_ub = []
    b_ub = []
    # Player 1: sum_j s_ij * u1(i,j) >= sum_j s_ij * u1(i',j) for all i,i'
    for i in range(num_player_1_actions):
        for ip in range(num_player_1_actions):
            if i == ip:
                continue
            row = [0] * numvars
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q1[i][j] - Q1[ip][j])
            A_ub.append(row)
            b_ub.append(0)
    # Player 2: sum_i s_ij * u2(i,j) >= sum_i s_ij * u2(i,j') for all j,j'
    for j in range(num_player_2_actions):
        for jp in range(num_player_2_actions):
            if j == jp:
                continue
            row = [0] * numvars
            for i in range(num_player_1_actions):
                row[i * num_player_2_actions + j] = -(Q2[i][j] - Q2[i][jp])
            A_ub.append(row)
            b_ub.append(0)

    # sum s_ij = 1
    A_eq = [[1] * numvars]
    b_eq = [1]

    # s_ij >= 0
    b = [(0, None) for _ in range(numvars)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')

    opt_social_welfare = -res.fun
    opt_ce = [[res.x[i * num_player_2_actions + j] for j in range(num_player_2_actions)]
              for i in range(num_player_1_actions)]
    return opt_social_welfare, opt_ce # return optimal social welfare and optimal CE.


def compute_two_player_social_welfare_maximzing_cce_via_lp(Q1, Q2):
    """ Given utility matries Q1, Q2 for both players, compute the social welfare
        maximizing CCE via linear programming.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    num_player_1_actions = len(Q1)
    num_player_2_actions = len(Q1[0])
    numvars = num_player_1_actions * num_player_2_actions
    # Objective: maximize sum s_ij * (Q1[i][j] + Q2[i][j])
    c = [0] * numvars
    for i in range(num_player_1_actions):
        for j in range(num_player_2_actions):
            c[i * num_player_2_actions + j] = -(Q1[i][j] + Q2[i][j])

    # CCE constraints
    A_ub = []
    b_ub = []
    # Player 1: sum_{i,j} s_ij * u1(i,j) >= sum_{i,j} s_ij * u1(i',j) for all i'
    for ip in range(num_player_1_actions):
        row = [0] * numvars
        for i in range(num_player_1_actions):
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q1[i][j] - Q1[ip][j])
        A_ub.append(row)
        b_ub.append(0)
    # Player 2: sum_{i,j} s_ij * u2(i,j) >= sum_{i,j} s_ij * u2(i,j') for all j'
    for jp in range(num_player_2_actions):
        row = [0] * numvars
        for i in range(num_player_1_actions):
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q2[i][j] - Q2[i][jp])
        A_ub.append(row)
        b_ub.append(0)

    # sum s_ij = 1
    A_eq = [[1] * numvars]
    b_eq = [1]

    # s_ij >= 0
    b = [(0, None) for _ in range(numvars)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')

    opt_social_welfare = -res.fun
    opt_cce = [[res.x[i * num_player_2_actions + j] for j in range(num_player_2_actions)]
               for i in range(num_player_1_actions)]
    return opt_social_welfare, opt_cce # return optimal social welfare and optimal CCE.

def compute_two_player_egal_welfare_maximzing_ce_via_lp(Q1, Q2):
    """ Given utility matries Q1, Q2 for both players, compute the egalitarian
        welfare-maximizing CE via linear programming.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    num_player_1_actions = len(Q1)
    num_player_2_actions = len(Q1[0])
    numvars = num_player_1_actions * num_player_2_actions + 1
    # Objective: maximize v
    c = [0] * numvars
    c[numvars - 1] = -1

    # Constraints
    A_ub = []
    b_ub = []
    # v <= sum s_ij * Q1[i][j] and v <= sum s_ij * Q2[i][j]
    temp1 = []
    temp2 = []
    for i in range(num_player_1_actions):
        for j in range(num_player_2_actions):
            temp1.append(-Q1[i][j])
            temp2.append(-Q2[i][j])
    temp1.append(1)
    temp2.append(1)
    A_ub.append(temp1)
    A_ub.append(temp2)
    b_ub.extend([0, 0])
    # CE constraints for player 1
    for i in range(num_player_1_actions):
        for ip in range(num_player_1_actions):
            if i == ip:
                continue
            row = [0] * numvars
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q1[i][j] - Q1[ip][j])
            A_ub.append(row)
            b_ub.append(0)
    # CE constraints for player 2
    for j in range(num_player_2_actions):
        for jp in range(num_player_2_actions):
            if j == jp:
                continue
            row = [0] * numvars
            for i in range(num_player_1_actions):
                row[i * num_player_2_actions + j] = -(Q2[i][j] - Q2[i][jp])
            A_ub.append(row)
            b_ub.append(0)

    # sum s_ij = 1
    A_eq = [[1] * (numvars - 1) + [0]]
    b_eq = [1]

    # Variable bounds (s_ij >= 0, v unrestricted)
    b = [(0, None) for _ in range(numvars - 1)] + [(None, None)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')

    opt_egal_welfare = res.x[numvars - 1]
    opt_ce = [[res.x[i * num_player_2_actions + j] for j in range(num_player_2_actions)]
              for i in range(num_player_1_actions)]
    return opt_egal_welfare, opt_ce # return optimal egalitarian welfare and optimal CE.


def compute_two_player_egal_welfare_maximzing_cce_via_lp(Q1, Q2):
    """ Given utility matries Q1, Q2 for both players, compute the egalitarian
        welfare-maximizing CCE via linear programming.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    num_player_1_actions = len(Q1)
    num_player_2_actions = len(Q1[0])
    numvars = num_player_1_actions * num_player_2_actions + 1
    # Objective: maximize v
    c = [0] * numvars
    c[numvars - 1] = -1

    # Constraints
    A_ub = []
    b_ub = []
    # v <= sum s_ij * Q1[i][j] and v <= sum s_ij * Q2[i][j]
    temp1 = []
    temp2 = []
    for i in range(num_player_1_actions):
        for j in range(num_player_2_actions):
            temp1.append(-Q1[i][j])
            temp2.append(-Q2[i][j])
    temp1.append(1)
    temp2.append(1)
    A_ub.append(temp1)
    A_ub.append(temp2)
    b_ub.extend([0, 0])
    # CCE constraints for player 1
    for ip in range(num_player_1_actions):
        row = [0] * numvars
        for i in range(num_player_1_actions):
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q1[i][j] - Q1[ip][j])
        A_ub.append(row)
        b_ub.append(0)
    # CCE constraints for player 2
    for jp in range(num_player_2_actions):
        row = [0] * numvars
        for i in range(num_player_1_actions):
            for j in range(num_player_2_actions):
                row[i * num_player_2_actions + j] = -(Q2[i][j] - Q2[i][jp])
        A_ub.append(row)
        b_ub.append(0)

    # sum s_ij = 1
    A_eq = [[1] * (numvars - 1) + [0]]
    b_eq = [1]

    # Variable bounds (s_ij >= 0, v unrestricted)
    b = [(0, None) for _ in range(numvars - 1)] + [(None, None)]

    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=b, method='highs')

    opt_egal_welfare = res.x[numvars - 1]
    opt_cce = [[res.x[i * num_player_2_actions + j] for j in range(num_player_2_actions)]
               for i in range(num_player_1_actions)]
    return opt_egal_welfare, opt_cce # return optimal egalitarian welfare and optimal CCE.


