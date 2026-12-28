"""실습 데이터의 선형 커널과 RBF 커널 비교."""
from sklearn.metrics import mean_squared_error
from sklearn.svm import SVR

train_x = [[-10], [-9], [-8], [-7], [-6], [-5], [-4], [-3], [-2], [-1], [0], [1], [2], [3], [4], [5], [6], [7], [8], [9]]
train_y = [202.45, 203.32, 171.74, 85.7, 112.88, 67.83, 81.82, 35.49, 8.79, 20.1, 36.63, 22.92, 118.65, 128.87, 72.08, 172.25, 181.01, 172.66, 177.26, 257.52]
test_x = [[-5.5], [-4.5], [-3.5], [-2.5], [-1.5], [-0.5], [0.5], [1.5], [2.5], [3.5], [4.5]]
test_y = [90.99, 117.63, 13.24, 87.68, 41.47, 87.32, 74.59, 45.86, 70.15, 74.28, 158.94]

for kernel in ("linear", "rbf"):
    model = SVR(kernel=kernel)
    model.fit(train_x, train_y)
    predicted = model.predict(test_x)
    rmse = mean_squared_error(test_y, predicted) ** 0.5
    print(f"{kernel} RMSE = {rmse:.4f}")
