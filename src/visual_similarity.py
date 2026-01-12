import os
import numpy as np
from visual_embeddings import extract_embedding


def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


if __name__ == "__main__":
    image_dir = "data/images"

    # Pick 3 images manually
    image_files = sorted(os.listdir(image_dir))[:3]

    print("Comparing images:")
    for img in image_files:
        print("-", img)

    embeddings = {}
    for img in image_files:
        path = os.path.join(image_dir, img)
        embeddings[img] = extract_embedding(path)

    print("\nPairwise visual similarity:\n")

    for i in range(len(image_files)):
        for j in range(i + 1, len(image_files)):
            img1 = image_files[i]
            img2 = image_files[j]
            sim = cosine_similarity(embeddings[img1], embeddings[img2])
            print(f"{img1} vs {img2}: {sim:.3f}")
