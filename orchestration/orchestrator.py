from AGENTS import collection_agent, concept_agent, materials_agent, review_agent, trend_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "trend": trend_agent.run(case),
        "concept": concept_agent.run(case),
        "collection": collection_agent.run(case),
        "materials": materials_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
