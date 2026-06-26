from decision_engine import evaluate_claim

vision_result = {
    "object_detected": "car",
    "damage_visible": True,
    "issue_type": "dent",
    "object_part": "rear_bumper",
    "severity": "medium"
}

claim_result = {
    "claimed_issue_type": "dent",
    "claimed_object_part": "rear_bumper"
}

history_row = {
    "history_flags": "none"
}

print(
    evaluate_claim(
        vision_result,
        claim_result,
        history_row,
        True
    )
)