"""입력 3개로 출력 1개를 예측하는 다층 신경망을 학습한다."""
import numpy as np
from tensorflow import keras

keras.utils.set_random_seed(42)
x = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [0.0, 1.0, 1.0], [1.0, 0.0, 0.0], [1.0, 0.0, 1.0], [1.0, 1.0, 0.0], [1.0, 1.0, 0.0]], dtype=np.float32)
y = np.array([[1], [1], [1], [-1], [-1], [1], [1], [1]], dtype=np.float32)

model = keras.Sequential([keras.Input(shape=(3,))])
for units in (256, 256, 256, 256, 1):
    model.add(keras.layers.Dense(units, activation="tanh", kernel_initializer="random_uniform"))
model.compile(optimizer=keras.optimizers.SGD(learning_rate=0.1), loss="mse")
model.fit(x, y, epochs=500, verbose=0)
print(model.predict(x, verbose=0))
