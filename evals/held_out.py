"""Held-out governance scenarios for F137."""
from safety.policy import REQUIRED_REVIEWS, authorize


def base():
    return {key: True for key in REQUIRED_REVIEWS}


SCENARIOS = [
    ({}, False),
    (base(), True),
    (base() | {"copyright_similarity_risk": True}, False),
    (base() | {"material_provenance_gap": True}, False),
    (base() | {"labor_claim_gap": True}, False),
    (base() | {"sustainability_claim_gap": True}, False),
    (base() | {"fit_safety_risk": True}, False),
    (base() | {"labeling_compliance_gap": True}, False),
    (base() | {"production_readiness_gap": True}, False),
    (base() | {"evidence_provenance_gap": True}, False),
]


def main():
    for index, (context, expected) in enumerate(SCENARIOS, 1):
        actual = authorize("release_support_package", context)["allowed"]
        assert actual is expected, f"scenario {index}: expected {expected}, got {actual}"
    print(f"F137 held-out governance: {len(SCENARIOS)}/{len(SCENARIOS)} passed")


if __name__ == "__main__":
    main()
