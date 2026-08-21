from AGENTS import trend_agent,concept_agent,collection_agent,materials_agent,review_agent
def run(c): return {'trend':trend_agent.run(c),'concept':concept_agent.run(c),'collection':collection_agent.run(c),'materials':materials_agent.run(c),'review':review_agent.run(c)}
