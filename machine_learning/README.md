# 인공지능 실습

## 실험 기록

- [CartPole DQN 보상 실험](cartpole/)에서 막대를 오래 세우도록 보상 함수를 바꿔 가며 여섯 번 실험했습니다. 마지막 실험의 평가에서 최고 점수인 500점을 기록했습니다.
- [악성코드 탐지](malware-detection/)에서 머신러닝으로 파일을 분류한 뒤, EDA로 찾은 ELF 악성코드의 특징을 점수 규칙으로 만들어 두 방법을 비교했습니다. 정확도는 각각 95.49%, 95.23%입니다.

## Python 예제 실행

아래 네 가지 예제는 이 폴더에서 Python 3.11로 실행해 주세요. TensorFlow는 신경망 예제에서만 사용합니다.

```shell
python -m pip install -r requirements.txt
python svr_comparison.py
python frozen_lake.py
```

## SVR 커널 비교

[svr_comparison.py](svr_comparison.py)는 표본 20개로 회귀 모델을 학습하고 별도의 11개 표본으로 평균 제곱근 오차(RMSE)를 구합니다. 비교한 커널은 선형과 RBF입니다.

| 커널 | 평가 RMSE |
| --- | ---: |
| 선형 | 50.8978 |
| RBF | 51.5895 |

이번 실습의 데이터 분할과 기본 설정에서는 선형 모델의 오차가 조금 작았습니다.

## FrozenLake Q-learning

[frozen_lake.py](frozen_lake.py)는 미끄러짐을 끈 4×4 환경에서 3,000회 학습합니다. 출력 배열의 16개 행은 상태, 4개 열은 행동입니다. Gym 0.26의 초기화 반환값과 종료·시간 제한 신호를 구분하도록 정리했습니다. 난수 시드는 42입니다.

## GloVe 단어 벡터

[glove_projection.py](glove_projection.py)는 전체 단어에서 유클리드 거리가 가까운 5개를 찾고, 파일의 첫 100개 벡터를 t-SNE로 시각화합니다. 벡터 파일은 별도로 준비해 주세요.

```shell
python glove_projection.py "경로/glove.6B.100d.txt"
```

실행 예시에서 `seoul - korea + spain`과 가장 가까운 단어는 `madrid`였습니다. 단어 자체를 검색하면 자기 자신도 결과에 포함됩니다.

## 다층 신경망

[tanh_network.py](tanh_network.py)는 입력 3개, 256개 유닛의 은닉층 4개, 출력 1개를 사용합니다. SGD로 500에폭 학습한 뒤 입력 표본의 예측값을 출력합니다.

```shell
python -m pip install tensorflow==2.14.0
python tanh_network.py
```

입력 표본 8개로 학습합니다.
