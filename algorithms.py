from mdp import ACTIONS

def value_iteration(env, gamma):
    V = {s: 0 for s in env.states()}

    for _ in range(30):
        newV = V.copy()
        for s in env.states():
            if env.terminal(s):
                continue
            values = []
            for a in ACTIONS:
                total = 0
                for ns, p in env.transitions(s, a).items():
                    total += p * (env.reward(ns) + gamma * V[ns])
                values.append(total)
            newV[s] = max(values)
        V = newV

    policy = {}
    for s in env.states():
        best = None
        best_val = -999
        for a in ACTIONS:
            total = 0
            for ns, p in env.transitions(s, a).items():
                total += p * (env.reward(ns) + gamma * V[ns])
            if total > best_val:
                best_val = total
                best = a
        policy[s] = best

    return V, policy


def policy_iteration(env, gamma):
    policy = {s: 'UP' for s in env.states()}
    V = {s: 0 for s in env.states()}

    for _ in range(10):
        for _ in range(20):
            for s in env.states():
                if env.terminal(s):
                    continue
                a = policy[s]
                V[s] = sum(
                    p * (env.reward(ns) + gamma * V[ns])
                    for ns, p in env.transitions(s, a).items()
                )

        for s in env.states():
            best = None
            best_val = -999
            for a in ACTIONS:
                total = sum(
                    p * (env.reward(ns) + gamma * V[ns])
                    for ns, p in env.transitions(s, a).items()
                )
                if total > best_val:
                    best_val = total
                    best = a
            policy[s] = best

    return V, policy
