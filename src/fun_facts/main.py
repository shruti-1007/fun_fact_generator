
from .database.operations import get_random_fact, get_all_communities


def get_community():
    communities = get_all_communities()
    options = communities + ["Random"]

    while True:
        print("\nChoose a community:")

        for idx, community in enumerate(options, start=1):
            print(f"{idx}. {community}")

        try:
            community_idx = int(input("Enter your choice: "))

            if 1 <= community_idx <= len(options):
                selected = options[community_idx - 1]

                if selected == "Random":
                    return "random"

                return selected

            print(f"Please choose a number between 1 and {len(options)}.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_fact():
    community = get_community()
    fact = get_random_fact(community)

    if fact is None:
        return "No facts found for this community yet."

    return fact


if __name__ == "__main__":
    print(get_fact())
