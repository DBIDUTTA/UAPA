from unittest import result

from backend.graph.state import GraphState
from backend.graph.workflow import build_graph


def main():

    graph = build_graph()

    state = GraphState(
        user_query="Build me a gaming PC under ₹100000 with an NVIDIA GPU."
    )

    result = graph.invoke(state)

    print(result)

    print()

    print("Intent")
    print(result.procurement_intent)

    print()

    print("Constraints")
    print(result.constraints)

    print()

    print("Research Plan")
    print(result.research_plan)

    print()

    print("Official URLs")
    print(result.official_urls)

    print()

    print("Products")
    for p in result.products:
        print(p)

    print()

    print("Marketplace Products")
    for p in result.marketplace_products:
        print(p)

if __name__ == "__main__":
    main()