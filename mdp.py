ACTIONS = ['UP', 'DOWN', 'LEFT', 'RIGHT']

class GridWorld:
    def __init__(self):
        self.rows = 4
        self.cols = 4
        self.goal = (3, 3)
        self.bad = (3, 0)
        self.block = (1, 1)

    def states(self):
        s = []
        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) != self.block:
                    s.append((r, c))
        return s

    def terminal(self, s):
        return s == self.goal or s == self.bad

    def reward(self, s):
        if s == self.goal:
            return 10
        if s == self.bad:
            return -10
        return -0.1

    def move(self, s, a):
        r, c = s
        if a == 'UP': r -= 1
        if a == 'DOWN': r += 1
        if a == 'LEFT': c -= 1
        if a == 'RIGHT': c += 1

        if r < 0 or r > 3 or c < 0 or c > 3:
            return s
        if (r, c) == self.block:
            return s
        return (r, c)

    def transitions(self, s, a):
        p = {}
        p[self.move(s, a)] = 0.8
        for other in ACTIONS:
            if other != a:
                ns = self.move(s, other)
                p[ns] = p.get(ns, 0) + 0.2 / 3
        return p
