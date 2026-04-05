from env import WarehouseEnv
import random

def run_episode(level):
    env = WarehouseEnv(level=level)
    state = env.reset()

    total_reward = 0

    for _ in range(50):
        action = random.randint(0, 3)
        state, reward, done = env.step(action)
        total_reward += reward

        if done:
            break

    return min(1.0, total_reward)

def grade():
    scores = {
        "easy": run_episode("easy"),
        "medium": run_episode("medium"),
        "hard": run_episode("hard"),
    }
    return scores
