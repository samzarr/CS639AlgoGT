"""
    Utilities to compute Nash equilibria in zero sum games.
"""

import math
import numpy as np
from scipy.optimize import linprog


def compute_tpzsg_ne_via_lp(Q):
    """ Given the payoff matrix Q in a zero sum game, compute a Nash equilibrium.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    Q = np.array(Q, dtype=float)
    num_player_1_actions = len(Q)
    num_player_2_actions = len(Q[0])
    player_1_ne_strategy = [0] * num_player_1_actions
    player_2_ne_strategy = [0] * num_player_2_actions
    # Player 1 solves max_x,v v s.t. Q^T x >= v1, x in simplex.
    c1 = np.concatenate([np.zeros(num_player_1_actions), [-1.0]])
    a_ub_1 = np.hstack([-Q.T, np.ones((num_player_2_actions, 1))])
    b_ub_1 = np.zeros(num_player_2_actions)
    a_eq_1 = np.concatenate([np.ones(num_player_1_actions), [0.0]])[None, :]
    b_eq_1 = np.array([1.0])
    bounds_1 = [(0.0, None)] * num_player_1_actions + [(None, None)]
    res_1 = linprog(
        c1, A_ub=a_ub_1, b_ub=b_ub_1, A_eq=a_eq_1, b_eq=b_eq_1,
        bounds=bounds_1, method='highs')

    # Player 2 solves min_y,w w s.t. Q y <= w1, y in simplex.
    c2 = np.concatenate([np.zeros(num_player_2_actions), [1.0]])
    a_ub_2 = np.hstack([Q, -np.ones((num_player_1_actions, 1))])
    b_ub_2 = np.zeros(num_player_1_actions)
    a_eq_2 = np.concatenate([np.ones(num_player_2_actions), [0.0]])[None, :]
    b_eq_2 = np.array([1.0])
    bounds_2 = [(0.0, None)] * num_player_2_actions + [(None, None)]
    res_2 = linprog(
        c2, A_ub=a_ub_2, b_ub=b_ub_2, A_eq=a_eq_2, b_eq=b_eq_2,
        bounds=bounds_2, method='highs')

    if not res_1.success or not res_2.success:
        raise RuntimeError(
            f'LP solve failed. Player 1 success={res_1.success}, Player 2 success={res_2.success}')

    player_1_ne_strategy = _project_to_simplex(res_1.x[:num_player_1_actions]).tolist()
    player_2_ne_strategy = _project_to_simplex(res_2.x[:num_player_2_actions]).tolist()
    return player_1_ne_strategy, player_2_ne_strategy


class Hedge:
    """ A class to implement Hedge. """

    def __init__(self, num_actions, eta):
        """ Constructor.
            Input is the learning rate.
        """
        self.num_actions = num_actions
        self.eta = eta
        self.cumulative_losses = np.zeros(self.num_actions, dtype=float)

    def update(self, losses_for_curr_round):
        """ Update the cumulative losses for Hedge.
            Here losses_for_curr_round is a list of size self.num_actions which contains
            the loss of each action in the current iteration.
        """ 
        self.cumulative_losses += losses_for_curr_round

    def get_pt(self):
        """ Returns a probability distribution over the actions to be played in the
            current round, based on the cumulative losses.
        """
        # Use the log-sum-exp trick to avoid overflow/underflow in exp(-eta * L_t(a)).
        log_weights = -self.eta * self.cumulative_losses
        max_log_weight = float(np.max(log_weights))
        weights = np.exp(log_weights - max_log_weight)
        return weights / np.sum(weights)


def compute_tpzsg_approx_ne_via_nrd(Q, eps):
    """ Given the payoff matrix Q in a zero sum game and an approximation parameter eps,
        compute an eps-approximate NE via no regret dynamics.
        Both matrices (or list of lists) should have dimension m x n where m is the number
        of actions for player 1 and n is the number of actions for player 2.
    """
    Q = np.array(Q, dtype=float)
    max_abs_entry = float(np.max(np.abs(Q)))
    if max_abs_entry > 0:
        payoff_scale = 2.0 * max_abs_entry
        Q_for_losses = Q / payoff_scale
        effective_eps = eps / payoff_scale
    else:
        payoff_scale = 1.0
        Q_for_losses = Q.copy()
        effective_eps = eps
    num_player_1_actions = len(Q)
    num_player_2_actions = len(Q[0])
    player_1_approx_ne_strategy = [0] * num_player_1_actions
    player_2_approx_ne_strategy = [0] * num_player_2_actions
    num_iters = math.ceil(
        16 * math.log(max(num_player_1_actions, num_player_2_actions)) / (effective_eps ** 2))
    eta_1 = math.sqrt(math.log(num_player_1_actions)/num_iters) # Learning rate for player 1
    eta_2 = math.sqrt(math.log(num_player_2_actions)/num_iters) # Learning rate for player 2
    # You may follow the template below to implement no regret dynamics (NRD) using the Hedge
    # class above ---------------------------------------------------------------------------
    hedge_1 = Hedge(num_player_1_actions, eta_1)
    hedge_2 = Hedge(num_player_2_actions, eta_2)
    cumulative_strategy_1 = np.zeros(num_player_1_actions, dtype=float)
    cumulative_strategy_2 = np.zeros(num_player_2_actions, dtype=float)
    for _ in range(num_iters): # Run NRD for num_iters iterations --------------------------------
        xt = hedge_1.get_pt() # Get probability distribution for player 1 for current round
        yt = hedge_2.get_pt() # Get probability distribution for player 2 for current round
        cumulative_strategy_1 += xt
        cumulative_strategy_2 += yt
        # Compute losses from the normalized payoff matrix so each coordinate lies in [0, 1].
        losses_for_player_1 = 0.5 - Q_for_losses.dot(yt)
        losses_for_player_2 = 0.5 + Q_for_losses.T.dot(xt)
        # Update Hedge -----------------------------------------------------------------------------
        hedge_1.update(losses_for_player_1)
        hedge_2.update(losses_for_player_2)
    player_1_approx_ne_strategy = _project_to_simplex(
        cumulative_strategy_1 / num_iters).tolist()
    player_2_approx_ne_strategy = _project_to_simplex(
        cumulative_strategy_2 / num_iters).tolist()
    return player_1_approx_ne_strategy, player_2_approx_ne_strategy


def _project_to_simplex(strategy):
    """Clean up tiny numerical noise and renormalize onto the simplex."""
    strategy = np.array(strategy, dtype=float)
    strategy[strategy < 0] = 0.0
    total = float(np.sum(strategy))
    if total == 0:
        return np.ones(len(strategy), dtype=float) / len(strategy)
    return strategy / total
