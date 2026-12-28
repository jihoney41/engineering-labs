"""미끄러지지 않는 4×4 FrozenLake에서 Q 테이블을 학습한다."""
import gym
import numpy as np


def train(seed=42):
    env = gym.make("FrozenLake-v1", is_slippery=False)
    rng = np.random.default_rng(seed)
    q = np.zeros((env.observation_space.n, env.action_space.n))
    epsilon = 1.0
    try:
        for episode in range(3000):
            state, _ = env.reset(seed=seed if episode == 0 else None)
            for _ in range(100):
                epsilon = max(0.01, epsilon * 0.999)
                if rng.random() < epsilon:
                    action = int(rng.integers(env.action_space.n))
                else:
                    best = np.flatnonzero(q[state] == q[state].max())
                    action = int(rng.choice(best))
                next_state, reward, terminated, truncated, _ = env.step(action)
                target = reward if terminated else reward + 0.99 * q[next_state].max()
                q[state, action] += 0.90 * (target - q[state, action])
                state = next_state
                if terminated or truncated:
                    break
    finally:
        env.close()
    return q


if __name__ == "__main__":
    np.set_printoptions(precision=2)
    print(train())
