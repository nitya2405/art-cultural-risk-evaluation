import pandas as pd

CSV_PATH = "data/metadata/met_textiles_sample.csv"


def has_value(x):
    return pd.notna(x) and str(x).strip() != ""


def assign_confidence(row):
    has_culture = has_value(row["culture"])
    has_region = has_value(row["region"])
    has_period = has_value(row["period"])
    has_dynasty = has_value(row["dynasty"])
    has_object_date = has_value(row["object_date"])

    # High confidence: cultural + historical
    if (has_culture or has_region) and (has_period or has_dynasty):
        return "high"

    # Medium confidence: historical but no cultural anchor
    if has_period or has_dynasty:
        return "medium"

    # Low confidence: only weak dating or nothing
    if has_object_date:
        return "low"

    return "low"


def main():
    df = pd.read_csv(CSV_PATH)

    df["confidence_level"] = df.apply(assign_confidence, axis=1)

    df.to_csv(CSV_PATH, index=False)

    print("Confidence levels assigned.")
    print(df["confidence_level"].value_counts())


if __name__ == "__main__":
    main()
