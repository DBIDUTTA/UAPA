from backend.connectors.search_executor import SearchExecutor
from backend.schemas.research import ResearchPlan, SearchTask


def main():

    plan = ResearchPlan(
        search_tasks=[
            SearchTask(
                query="Dell RTX laptop under ₹100000",
                source="Amazon",
                priority=1,
            ),
            SearchTask(
                query="Dell RTX laptop under ₹100000",
                source="Flipkart",
                priority=2,
            ),
        ]
    )

    executor = SearchExecutor()

    products = executor.execute(plan.search_tasks)

    print()

    for product in products:
        print(product.model_dump())


if __name__ == "__main__":
    main()