"""GloVe 100차원 벡터에서 가까운 단어를 찾고 첫 100개 단어를 시각화합니다."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.manifold import TSNE


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vectors", type=Path, help="glove.6B.100d.txt 경로")
    args = parser.parse_args()
    words, vectors = [], []
    with args.vectors.open(encoding="utf-8") as file:
        for line in file:
            word, values = line.rstrip().split(" ", 1)
            words.append(word)
            vectors.append(np.fromstring(values, sep=" ", dtype=np.float32))
    matrix = np.stack(vectors)
    del vectors
    index = {word: i for i, word in enumerate(words)}

    def closest(query):
        distances = np.linalg.norm(matrix - query, axis=1)
        return [words[i] for i in np.argsort(distances)[:5]]

    for word in ("movie", "school", "oak"):
        print(word, closest(matrix[index[word]]))
    for a, b, c in (("seoul", "korea", "spain"), ("animal", "lion", "oak"),
                    ("queen", "king", "actress")):
        query = matrix[index[a]] - matrix[index[b]] + matrix[index[c]]
        print(f"{a} - {b} + {c}", closest(query))

    points = TSNE(n_components=2, random_state=0).fit_transform(matrix[:100])
    plt.figure(figsize=(12, 9))
    plt.scatter(points[:, 0], points[:, 1], s=10)
    for label, point in zip(words[:100], points):
        plt.annotate(label, xy=point, fontsize=8)
    plt.show()


if __name__ == "__main__":
    main()
