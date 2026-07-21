from backend.graph.state import GraphState


def build_debug_response(state: GraphState):

    return {

        "success": state.error is None,

        "error": state.error,

        "planner": (
            state.procurement_intent.model_dump()
            if state.procurement_intent
            else None
        ),

        "constraints": (
            state.constraints.model_dump()
            if state.constraints
            else None
        ),

        "research": (
            state.research_plan.model_dump()
            if state.research_plan
            else None
        ),

        "official_urls": state.official_urls,

        "products": [
            p.model_dump()
            for p in state.products
        ],

        "marketplace": [
            p.model_dump()
            for p in state.marketplace_products
        ],

        "ranking": [
            r.model_dump()
            for r in state.ranked_products
        ],

        "decision": (
            state.final_recommendation.model_dump()
            if state.final_recommendation
            else None
        ),
    }