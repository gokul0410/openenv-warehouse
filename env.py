import random

class WarehouseEnv:
    def __init__(self, size=5, level="easy"):
        self.size = size
        self.level = level
        self.reset()

    def reset(self):
        self.agent = [0, 0]
        self.goal = [self.size - 1, self.size - 1]

        # difficulty levels
        if self.level == "easy":
            self.obstacles = [[1, 1]]
        elif self.level == "medium":
            self.obstacles = [[1, 1], [2, 2]]
        else:
            self.obstacles = [[1, 1], [2, 2], [3, 1], [1, 3]]

        return self.state()

    def state(self):
        return {
            "agent": self.agent,
            "goal": self.goal,
            "obstacles": self.obstacles
        }

    def step(self, action):
        x, y = self.agent

        # actions: 0=up, 1=down, 2=left, 3=right
        if action == 0:
            x -= 1
        elif action == 1:
            x += 1
        elif action == 2:
            y -= 1
        elif action == 3:
            y += 1

        # boundary check
        if x < 0 or y < 0 or x >= self.size or y >= self.size:
            return self.state(), 0.0, False

        self.agent = [x, y]

        # hit obstacle
        if self.agent in self.obstacles:
            return self.state(), 0.0, True

        # reached goal
        if self.agent == self.goal:
            return self.state(), 1.0, True

        # normal step
        return self.state(), 0.1, False
