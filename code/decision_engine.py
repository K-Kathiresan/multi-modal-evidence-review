def text_match(a, b):

    a = str(a).lower().strip()
    b = str(b).lower().strip()

    if not a or not b:
        return False

    return (
        a in b
        or b in a
    )

def evaluate_claim(
    vision_result,
    claim_result,
    history_row,
    valid_image
):

    risk_flags = history_row["history_flags"]
    claimed_part = claim_result["claimed_object_part"]
    detected_part = vision_result["object_part"]

    part_match = text_match(
        claimed_part,
        detected_part
    )

    issue_match = (
    claim_result["claimed_issue_type"] != "unknown"
    and
    claim_result["claimed_issue_type"]
    ==
    vision_result["issue_type"]
)
    print("\nDEBUG")
    print("Claimed Part :", claimed_part)
    print("Detected Part:", detected_part)
    print("Part Match   :", part_match)
    print("Issue Match  :", issue_match)

    evidence_standard_met = (
    valid_image
    and vision_result["damage_visible"]
    and (
        issue_match
        or part_match
    )
)

    if not valid_image:
        claim_status = "not_enough_information"

    elif vision_result["object_detected"] == "unknown":
        claim_status = "not_enough_information"

    elif not vision_result["damage_visible"]:
        claim_status = "contradicted"

    elif issue_match and part_match:
        claim_status = "supported"

    else:
        claim_status = "manual_review"

    if claim_status == "supported":
        evidence_reason = (
            "Damage is visible and matches the claim."
        )

    elif claim_status == "contradicted":
        evidence_reason = (
            "No visible damage supports the claim."
        )

    elif claim_status == "manual_review":
        evidence_reason = (
            "Damage detected but does not fully match the claim."
        )

    else:
        evidence_reason = (
            "Insufficient evidence available."
        )

    if claim_status == "supported":
        justification = (
            f"Detected {vision_result['issue_type']} "
            f"on {vision_result['object_part']}."
        )

    elif claim_status == "contradicted":
        justification = (
            "Object detected but no visible damage found."
        )

    elif claim_status == "manual_review":
        justification = (
            f"Detected {vision_result['issue_type']} on "
            f"{vision_result['object_part']}, "
            f"which differs from the claim."
        )

    else:
        justification = (
            "Image quality or object detection was insufficient."
        )

    if claim_status == "manual_review":

        if risk_flags == "none":
            risk_flags = "claim_mismatch"

        else:
            risk_flags += ";claim_mismatch"

    return {
    "risk_flags": risk_flags,

    "evidence_standard_met":
        evidence_standard_met,

    "evidence_standard_met_reason":
        evidence_reason,

    "issue_type":
        vision_result["issue_type"],

    "object_part":
        vision_result["object_part"],

    "claim_status":
        claim_status,

    "claim_status_justification":
        justification,

    "supporting_image_ids":
        vision_result["supporting_image_ids"],

    "valid_image":
        valid_image,

    "severity":
        vision_result["severity"]
}