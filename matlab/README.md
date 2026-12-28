# MATLAB 수치해석과 계측 신호

MATLAB에서 이 폴더를 현재 폴더로 설정한 뒤 실습마다 새 그림 창을 열어 주세요. 입력값은 각 스크립트에 들어 있습니다.

```matlab
figure; run('numerical/exer1707.m')
figure; run('signals/disp2.m')
```

## 수치해석

| 스크립트 | 관찰할 내용 |
| --- | --- |
| [exer1707.m](numerical/exer1707.m) | 룽게 함수와 4차·10차 보간 다항식을 비교해 양 끝에서 오차가 어떻게 변하는지 확인합니다. |
| [exp2108.m](numerical/exp2108.m) | 등고선 위에서 음의 기울기 벡터가 가리키는 방향을 확인합니다. |
| [review2.m](numerical/review2.m) | 같은 표본으로 3차 다항식 회귀, 선형 보간, 3차 스플라인, 끝점 기울기를 지정한 스플라인을 비교합니다. |

## 계측공학

| 스크립트 | 관찰할 내용 |
| --- | --- |
| [disp1.m](signals/disp1.m) | 기본 진동에 두 배 각주파수의 성분을 더한 변위 |
| [disp2.m](signals/disp2.m) | 30 rad/s와 33 rad/s 성분이 겹칠 때 나타나는 맥놀이 |
| [disp5.m](signals/disp5.m) | 홀수 고조파를 3개와 5개 합성한 파형의 차이 |
| [time_amp.m](signals/time_amp.m) | 500 Hz 기본파와 고조파를 합성한 시간 신호 |
