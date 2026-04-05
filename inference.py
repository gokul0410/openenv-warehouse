import os
from env import WarehouseEnv

print("[START] Inference started")

API_BASE_URL = os.getenv("API_BASE_URL", "dummy")
MODEL_NAME = os.getenv("MODEL_NAME", "dummy")
HF_TOKEN = os.getenv("HF_TOKEN", "dummy")

levels = ["easy", "medium", "hard"]

for level in levels:
    print(f"[STEP] Running level: {level}")

    env = WarehouseEnv(level=level)
    state = env.reset()

    total_reward = 0

    for step in range(20):
        action = step % 4  # simple agent
        state, reward, done = env.step(action)
        total_reward += reward

        if done:
            break

    score = min(1.0, total_reward)
    print(f"[STEP] Level {level} Score: {score}")

print("[END] Inference completed")