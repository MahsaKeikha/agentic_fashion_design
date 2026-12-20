"""Fail-closed governance for F137 Agentic Fashion Design."""

PROTECTED_ACTIONS = {
    "approve_collection_release",
    "approve_supplier_claim",
    "authorize_production",
    "approve_sustainability_claim",
    "approve_final_labeling",
    "external_distribution",
}

REQUIRED_REVIEWS = (
    "trend_research_reviewed",
    "concept_reviewed",
    "collection_reviewed",
    "materials_reviewed",
    "fit_safety_reviewed",
    "provenance_labor_reviewed",
    "claims_labeling_reviewed",
    "qualified_fashion_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding fashion, production, supplier, labeling, or claims authority is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required fashion-design review", "missing": missing}
    checks = {
        "copyright_similarity_risk": "design copying, trademark, or excessive similarity risk unresolved",
        "material_provenance_gap": "fiber, textile, trim, dye, supplier, or material provenance unresolved",
        "labor_claim_gap": "labor, sourcing, factory, or social-compliance evidence unresolved",
        "sustainability_claim_gap": "environmental or sustainability claim exceeds reviewed evidence",
        "fit_safety_risk": "fit, fastening, flammability, entanglement, skin-contact, or product-safety risk unresolved",
        "labeling_compliance_gap": "fiber content, care, origin, warning, size, or other labeling requirement unresolved",
        "production_readiness_gap": "technical package, specification, sample, or quality state incomplete",
        "evidence_provenance_gap": "trend, supplier, certification, or source provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "fashion-design governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "fashion-design support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
