import pandas as pd
import numpy as np
import os
from visual_embeddings import extract_embedding
from visual_similarity import cosine_similarity

CSV_PATH = "data/metadata/met_textiles_sample.csv"
IMAGE_DIR = "data/images"

CONFIDENCE_WEIGHTS = {
    "high": 1.0,
    "medium": 0.6,
    "low": 0.3
}


def main():
    df = pd.read_csv(CSV_PATH)

    # keep only unique artifacts
    df = df.drop_duplicates(subset="object_id")

    # take first 3 unique artifacts
    sample = df.head(3).to_dict(orient="records")

    embeddings = {}
    for row in sample:
        obj_id = int(row["object_id"])
        img_path = os.path.join(IMAGE_DIR, f"{obj_id}.jpg")
        embeddings[obj_id] = extract_embedding(img_path)

    print("\nRisk-Aware Similarity Scores:\n")

    for i in range(len(sample)):
        for j in range(i + 1, len(sample)):
            a = sample[i]
            b = sample[j]

            id_a = int(a["object_id"])
            id_b = int(b["object_id"])

            visual_sim = cosine_similarity(
                embeddings[id_a],
                embeddings[id_b]
            )

            weight = min(
                CONFIDENCE_WEIGHTS[a["confidence_level"]],
                CONFIDENCE_WEIGHTS[b["confidence_level"]]
            )

            risk_sim = visual_sim * weight

            print(
                f"{id_a} vs {id_b} | "
                f"visual={visual_sim:.3f} | "
                f"confidence_weight={weight} | "
                f"risk_score={risk_sim:.3f}"
            )


if __name__ == "__main__":
    main()
