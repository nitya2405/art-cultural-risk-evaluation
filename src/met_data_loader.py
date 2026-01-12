import requests
import os
import pandas as pd

BASE_URL = "https://collectionapi.metmuseum.org/public/collection/v1"


# -------------------------
# API HELPERS
# -------------------------

def get_textile_object_ids():
    response = requests.get(
        f"{BASE_URL}/search",
        params={
            "departmentId": 9,
            "hasImages": True,
            "q": "*"
        }
    )
    response.raise_for_status()
    return response.json()["objectIDs"]


def get_object_metadata(object_id):
    response = requests.get(f"{BASE_URL}/objects/{object_id}")
    response.raise_for_status()
    return response.json()


# -------------------------
# DATA MANAGEMENT
# -------------------------

def get_existing_object_ids(csv_path):
    if not os.path.exists(csv_path):
        return set()

    df = pd.read_csv(csv_path)
    return set(df["object_id"].astype(int).tolist())


def save_metadata(metadata, object_id):
    os.makedirs("data/metadata", exist_ok=True)

    record = {
        "object_id": object_id,
        "title": metadata.get("title"),
        "culture": metadata.get("culture"),
        "period": metadata.get("period"),
        "dynasty": metadata.get("dynasty"),
        "object_date": metadata.get("objectDate"),
        "medium": metadata.get("medium"),
        "country": metadata.get("country"),
        "region": metadata.get("region"),
        "image_url": metadata.get("primaryImageSmall")
    }

    df = pd.DataFrame([record])
    file_path = "data/metadata/met_textiles_sample.csv"

    if os.path.exists(file_path):
        df.to_csv(file_path, mode="a", header=False, index=False)
    else:
        df.to_csv(file_path, index=False)


def download_image(image_url, object_id):
    os.makedirs("data/images", exist_ok=True)

    img_data = requests.get(image_url).content
    file_path = f"data/images/{object_id}.jpg"

    with open(file_path, "wb") as f:
        f.write(img_data)


# -------------------------
# MAIN PIPELINE
# -------------------------

def collect_textile_samples(max_items=25):
    ids = get_textile_object_ids()
    csv_path = "data/metadata/met_textiles_sample.csv"

    print("Total object IDs fetched:", len(ids))

    existing_ids = get_existing_object_ids(csv_path)
    print("Existing IDs in CSV:", len(existing_ids))

    saved = 0

    for object_id in ids:
        if saved >= max_items:
            break

        if object_id in existing_ids:
            continue

        metadata = get_object_metadata(object_id)
        image_url = metadata.get("primaryImageSmall")

        if not image_url:
            continue

        save_metadata(metadata, object_id)
        download_image(image_url, object_id)

        saved += 1
        print(f"Saved {saved}/{max_items} artifacts")

    print("Finished. Total saved:", saved)



if __name__ == "__main__":
    collect_textile_samples(max_items=25)
