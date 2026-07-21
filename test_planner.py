from backend.agents.planner import PlannerAgent


def main():
    planner = PlannerAgent()

    query = "Build me a gaming PC under ₹100000 for 1440p gaming."

    result = planner.invoke(query)

    print("\n===== Planner Output =====")
    print(result)
    print("==========================\n")


if __name__ == "__main__":
    main()