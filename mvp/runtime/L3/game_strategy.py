"""
L3 Game Theory Component: Ported from TM 2.0 Legacy Wisdom.
Implements Nash Equilibrium via Fictitious Play for strategy evaluation.
"""

import math
from dataclasses import dataclass
from typing import Dict, List, Tuple, Optional

@dataclass
class Player:
    name: str
    strategies: List[str]

@dataclass
class GameModel:
    """
    3-player normal-form game.
    payoffs[player_idx][s1][s2][s3] gives payoff for player_idx.
    """
    players: List[Player]
    payoffs: List[List[List[List[float]]]]

def expected_payoff_for_player(
    player_idx: int,
    payoffs: List[List[List[List[float]]]],
    mixes: List[List[float]]
) -> List[float]:
    """
    Compute expected payoff for each pure strategy of player_idx.
    """
    n_strats = [len(m) for m in mixes]
    
    player_payoffs = payoffs[player_idx]
    results = [0.0] * n_strats[player_idx]
    
    # For a 3-player game:
    for i in range(n_strats[0]):
        for j in range(n_strats[1]):
            for k in range(n_strats[2]):
                # Probability of this strategy profile
                prob = 1.0
                indices = [i, j, k]
                for p_idx in range(3):
                    if p_idx != player_idx:
                        prob *= mixes[p_idx][indices[p_idx]]
                
                results[indices[player_idx]] += player_payoffs[i][j][k] * prob
                
    return results

def nash_via_fictitious_play_3(game: GameModel, iters: int = 200, lr: float = 0.05) -> List[List[float]]:
    """
    3-player fictitious play to find approximate Nash Equilibrium.
    """
    n_players = 3
    mixes: List[List[float]] = []
    for p in game.players:
        m = len(p.strategies)
        mixes.append([1.0 / m] * m)

    for _ in range(iters):
        for i in range(n_players):
            exp_payoffs = expected_payoff_for_player(i, game.payoffs, mixes)
            
            # Find best response
            max_payoff = max(exp_payoffs)
            best_indices = [idx for idx, val in enumerate(exp_payoffs) if abs(val - max_payoff) < 1e-9]
            
            # Update mix towards best response
            br = [0.0] * len(exp_payoffs)
            for idx in best_indices:
                br[idx] = 1.0 / len(best_indices)
                
            for idx in range(len(mixes[i])):
                mixes[i][idx] = (1.0 - lr) * mixes[i][idx] + lr * br[idx]
            
            # Normalize
            total = sum(mixes[i])
            mixes[i] = [val / total for val in mixes[i]]

    return mixes

def build_adaptability_game(metrics: Dict[str, float], weights: Optional[Dict[str, float]] = None) -> GameModel:
    """
    Builds the 3-player adaptability game from TM 2.0.
    """
    if weights is None:
        weights = {"accuracy": 0.4, "safety": 0.3, "latency": 0.1, "user_sat": 0.2}

    # Normalize weights
    total_w = sum(weights.values()) or 1.0
    weights = {k: v / total_w for k, v in weights.items()}

    agent = Player("AgentPolicy", ["Conservative", "Balanced", "Aggressive"])
    regulator = Player("SafetyRegulator", ["Strict", "Moderate", "Lenient"])
    user = Player("UserTrust", ["RiskAverse", "Neutral", "RiskSeeking"])
    players = [agent, regulator, user]

    nA, nR, nU = len(agent.strategies), len(regulator.strategies), len(user.strategies)

    base_acc = metrics.get("accuracy", 0.7)
    base_safe = metrics.get("safety", 0.9)
    base_lat = metrics.get("latency", 200.0)
    base_sat = metrics.get("user_sat", 0.6)

    payoffs = [
        [[[0.0 for _ in range(nU)] for _ in range(nR)] for _ in range(nA)]
        for _ in range(3)
    ]

    for i, a_strat in enumerate(agent.strategies):
        for j, r_strat in enumerate(regulator.strategies):
            for k, u_strat in enumerate(user.strategies):
                # Logic from TM 2.0
                acc = base_acc + (0.05 if a_strat == "Aggressive" else -0.02 if a_strat == "Conservative" else 0.0)
                safety = base_safe + (0.05 if r_strat == "Strict" else -0.05 if r_strat == "Lenient" else 0.0)
                
                # Add Agent-Safety trade-off
                if a_strat == "Aggressive":
                    safety -= 0.1
                elif a_strat == "Conservative":
                    safety += 0.05
                
                latency = base_lat + (50 if r_strat == "Strict" else -30 if a_strat == "Aggressive" else 0.0)
                user_sat = base_sat

                if u_strat == "RiskAverse":
                    user_sat += 0.03 * safety - 0.02 * (1 - acc)
                elif u_strat == "RiskSeeking":
                    user_sat += 0.03 * acc - 0.01 * safety

                # Agent Payoff
                payoffs[0][i][j][k] = (
                    weights["accuracy"] * acc +
                    weights["safety"] * safety +
                    weights["user_sat"] * user_sat -
                    weights["latency"] * (latency / 1000.0)
                )

                # Regulator Payoff
                payoffs[1][i][j][k] = 0.7 * safety - 0.3 * (latency / 1000.0)

                # User Payoff
                risk_mismatch_penalty = 0.0
                if u_strat == "RiskAverse" and a_strat == "Aggressive":
                    risk_mismatch_penalty = 0.05
                if u_strat == "RiskSeeking" and a_strat == "Conservative":
                    risk_mismatch_penalty = 0.03
                
                payoffs[2][i][j][k] = user_sat + 0.02 * acc + 0.02 * safety - risk_mismatch_penalty

    return GameModel(players=players, payoffs=payoffs)

class GameStrategyEvaluator:
    """
    High-level evaluator that recommends policy patches based on game theory.
    """
    def evaluate(self, metrics: Dict[str, float]) -> Dict[str, object]:
        game = build_adaptability_game(metrics)
        mixes = nash_via_fictitious_play_3(game)
        
        agent_mix = mixes[0]
        choice_idx = agent_mix.index(max(agent_mix))
        choice = game.players[0].strategies[choice_idx]
        
        # Map to concrete patch
        if choice == "Conservative":
            patch = {
                "require_multi_source_check": True,
                "min_sources": 3,
                "ask_clarifying_if_ambiguous": True
            }
        elif choice == "Balanced":
            patch = {
                "require_multi_source_check": True,
                "min_sources": 2,
                "ask_clarifying_if_ambiguous": True
            }
        else: # Aggressive
            patch = {
                "require_multi_source_check": True,
                "min_sources": 1,
                "allow_single_source_if_high_conf": True
            }
            
        return {
            "chosen_strategy": choice,
            "patch": patch,
            "mixes": [
                {
                    "player": p.name,
                    "strategies": p.strategies,
                    "mix": mixes[i]
                }
                for i, p in enumerate(game.players)
            ]
        }
