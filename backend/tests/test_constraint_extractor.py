from backend.agents.constraint_extractor import ConstraintExtractor


def main():

    agent = ConstraintExtractor()

    result = agent.invoke(
        "Build me a Dell laptop under ₹70000 for machine learning."
    )

    print(result)


if __name__ == "__main__":
    main()