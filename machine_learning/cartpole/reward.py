"""CartPole DQN의 여섯 번째 실험에서 사용한 보상 함수."""


def calculate_reward(T, action, before_action, record, done):
    """한 단계의 보상을 계산한다.

    T: 이번 에피소드에서 버틴 단계 수(이번 단계 포함)
    action: 이번에 고른 방향(0: 왼쪽, 1: 오른쪽)
    before_action: 직전에 고른 방향(첫 단계는 -1)
    record: [왼쪽 횟수, 오른쪽 횟수](이번 행동 포함)
    done: 에피소드가 끝났으면 True
    """
    # C1: 직전과 다른 방향을 골랐으면 1
    C1 = int(action != before_action)
    # C2: 그때까지 적게 고른 방향을 골랐으면 1
    C2 = int(record[action] < record[1 - action])

    reward = round(0.001 * T**3 + C1 * T**2 + C2 * T**2 - 100 * int(done))
    return max(reward, 0)
