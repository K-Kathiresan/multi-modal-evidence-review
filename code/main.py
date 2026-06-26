import pandas as pd
from pathlib import Path

from image_quality import analyze_image_quality
from vision_agent import analyze_images
from claim_parser import parse_claim
from decision_engine import evaluate_claim

print("=" * 80)
print("MULTI-MODAL EVIDENCE REVIEW")
print("=" * 80)

# ==========================================================

# LOAD DATA

# ==========================================================
import os

if os.path.exists("dataset/output.csv"):
    os.remove("dataset/output.csv")
print("\n[1] LOADING DATASETS")

claims_df = pd.read_csv("dataset/claims.csv").head(10)
history_df = pd.read_csv("dataset/user_history.csv")

print(f"Claims Loaded : {len(claims_df)}")
print(f"History Loaded: {len(history_df)}")

history_lookup = {
row["user_id"]: row
for _, row in history_df.iterrows()
}

# ==========================================================

# TEST SINGLE ROW

# ==========================================================
print(f"\nTotal Claims: {len(claims_df)}")
for _, row in claims_df.iterrows():
    print(f"\nProcessing User: {row['user_id']}")

    print("\n" + "=" * 80)
    print("PROCESSING CLAIM")
    print("=" * 80)

    print(f"User ID      : {row['user_id']}")
    print(f"Claim Object : {row['claim_object']}")

    # ==========================================================

    # IMAGE PATHS

    # ==========================================================

    print("\n[2] IMAGE PATHS")

    image_paths = row["image_paths"].split(";")

    for idx, path in enumerate(image_paths, start=1):
        print(f"Image {idx}: {path}")

    full_image_paths = [
    str(Path("dataset") / path)
    for path in image_paths
    ]

    print("\nResolved Paths:")

    for path in full_image_paths:
        print(path)

    # ==========================================================

    # PATH VALIDATION

    # ==========================================================

    print("\n[3] PATH VALIDATION")

    for path in full_image_paths:
        exists = Path(path).exists()
        print(f"{path} -> {exists}")

    # ==========================================================

    # IMAGE QUALITY

    # ==========================================================

    print("\n[4] IMAGE QUALITY ANALYSIS")

    quality_results = []
    usable_images = []

    for image_path in full_image_paths:

        result = analyze_image_quality(image_path)

        quality_results.append(result)

        print("\nImage:", image_path)
        print(result)

        if ("image_not_readable" not in result["issues"] and "blurry" not in result["issues"]):
            usable_images.append(image_path)


    print("\nUsable Images:")
    print(usable_images)

    valid_image = len(usable_images) > 0

    print("\nValid Image:")
    print(valid_image)

    # ==========================================================

    # VISION ANALYSIS

    # ==========================================================

    print("\n[5] VISION ANALYSIS")

    try:


        vision_result = analyze_images(
            usable_images
        )

        print(vision_result)


    except Exception as e:

        print("VISION ERROR")
        print(e)

        vision_result = {
            "object_detected": "unknown",
            "damage_visible": False,
            "issue_type": "unknown",
            "object_part": "",
            "severity": "unknown",
            "supporting_image_ids": []
        }

    # ==========================================================

    # CLAIM PARSER

    # ==========================================================

    print("\n[6] CLAIM PARSER")

    claim_result = parse_claim(
    row["user_claim"]
    )
    print("\nORIGINAL CLAIM:")
    print(row["user_claim"])
    print(claim_result)

    # ==========================================================

    # HISTORY LOOKUP

    # ==========================================================

    print("\n[7] USER HISTORY")

    history_row = history_lookup[
    row["user_id"]
    ]

    print("History Flag:")
    print(history_row["history_flags"])

    # ==========================================================

    # DECISION ENGINE

    # ==========================================================

    print("\n[8] DECISION ENGINE")

    decision_result = evaluate_claim(
    vision_result,
    claim_result,
    history_row,
    valid_image
    )

    print(decision_result)

    import csv

    with open(
        "dataset/output.csv",
        "a",
        newline="",
        encoding="utf-8"
    ) as f:

        writer = csv.writer(f)

        writer.writerow([
            row["user_id"],
            row["image_paths"],
            row["user_claim"],
            row["claim_object"],

            decision_result["evidence_standard_met"],
            decision_result["evidence_standard_met_reason"],
            decision_result["risk_flags"],
            decision_result["issue_type"],
            decision_result["object_part"],
            decision_result["claim_status"],
            decision_result["claim_status_justification"],
            decision_result["supporting_image_ids"],
            decision_result["valid_image"],
            decision_result["severity"]
        ])

    # ==========================================================

    # FINAL SUMMARY

    # ==========================================================

    print("\n" + "=" * 80)
    print("FINAL SUMMARY")
    print("=" * 80)

    print("\nVision Result:")
    print(vision_result)

    print("\nClaim Result:")
    print(claim_result)

    print("\nDecision Result:")
    print(decision_result)

    print("\nPROCESSING COMPLETE")