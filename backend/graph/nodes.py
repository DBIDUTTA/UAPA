from backend.agents.constraint_extractor import ConstraintExtractor
from backend.agents.planner import PlannerAgent
from backend.graph.errors import handle_node_error
from backend.graph.state import GraphState
from backend.agents.research_agent import ResearchAgent
from backend.connectors.search_connector import SearchConnector
from backend.connectors.page_extractor import PageExtractor
from backend.connectors.marketplace_connector import MarketplaceConnector
from backend.agents.ranking_agent import RankingAgent
from backend.agents.decision_agent import DecisionAgent

search_connector = SearchConnector()
page_extractor = PageExtractor()
marketplace_connector = MarketplaceConnector()
ranking_agent = RankingAgent()
decision_agent = DecisionAgent()


planner = PlannerAgent()
constraint_extractor = ConstraintExtractor()
research_agent = ResearchAgent()

def planner_node(state: GraphState) -> GraphState:
    """
    Planner Node
    """

    if state.error:
        return state

    try:
        state.procurement_intent = planner.invoke(
             {
                 "user_query": state.user_query
             }
        )

    except Exception as e:
        handle_node_error("Planner", e)
        state.error = str(e)

    return state


def constraint_node(state: GraphState) -> GraphState:
    """
    Constraint Extraction Node
    """

    if state.error:
        return state

    try:
        state.constraints = constraint_extractor.invoke(
            {
                "user_query": state.user_query
            }
        )

    except Exception as e:
        handle_node_error("Constraint Extractor", e)
        state.error = str(e)

    return state
def research_node(state: GraphState) -> GraphState:

    if state.error:
        return state

    try:

        state.research_plan = research_agent.invoke(
            {
                "user_query": state.user_query,
                "intent": state.procurement_intent.model_dump()
                if state.procurement_intent
                else None,
                "constraints": state.constraints.model_dump()
                if state.constraints
                else None,
            }
        )

    except Exception as e:
        handle_node_error("Research Agent", e)
        state.error = str(e)

    return state   

def search_node(state: GraphState) -> GraphState:

    if state.error:
        return state

    try:
        state.official_urls = search_connector.search(
            state.research_plan
        )

    except Exception as e:
        handle_node_error("Search Connector", e)
        state.error = str(e)

    return state

def extract_node(state: GraphState) -> GraphState:

    if state.error:
        return state

    try:
        state.products = page_extractor.extract(
            state.official_urls
        )

    except Exception as e:
        handle_node_error("Page Extractor", e)
        state.error = str(e)

    return state

def marketplace_node(state: GraphState) -> GraphState:

    if state.error:
        return state

    try:
        state.marketplace_products = marketplace_connector.search(
            state.products
        )

    except Exception as e:
        handle_node_error("Marketplace Connector", e)
        state.error = str(e)

    return state

def ranking_node(state: GraphState):

    if state.error:
        return state

    try:

        ranking_result = ranking_agent.invoke(
            {
                "user_query": state.user_query,
                "intent": state.procurement_intent.model_dump(),
                "constraints": state.constraints.model_dump(),
                "products": [
                    p.model_dump()
                    for p in state.marketplace_products
                ]
            }
        )
        print("\n================ RANKING RESULT ================\n")
        print(ranking_result.model_dump())
        print("\n===============================================\n")
        state.ranked_products = ranking_result.ranked_products

    except Exception as e:

        handle_node_error("Ranking", e)

        state.error = str(e)

    return state

def decision_node(state):

    if state.error:
        return state
    
    if not state.ranked_products:
        state.error = "No products found to recommend."
        return state

    try:

        state.final_recommendation = decision_agent.invoke(
            {
                "user_query": state.user_query,
                "intent": state.procurement_intent.model_dump(),
                "constraints": state.constraints.model_dump(),
                "ranking": [
                    p.model_dump()
                    for p in state.ranked_products
                ]
            }
        )

    except Exception as e:

        handle_node_error("Decision", e)

        state.error = str(e)

    return state