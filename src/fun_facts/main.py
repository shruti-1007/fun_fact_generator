from .database.operations import get_random_fact

communities = ["Newar", "Tamang", "Tharu", "Rai", "random"]


def get_community():
    community_idx = 100

    while community_idx > len(communities) or community_idx < 1:
        try:
            community_idx = int(input(
                "Choose a community:"
                "\n1. Newar"
                "\n2. Tamang"
                "\n3. Tharu"
                "\n4. Rai"
                "\n5. Random\n"
            ))

            if community_idx > len(communities) or community_idx < 1:
                print("Please choose a number between 1 and 5.")

        except ValueError:
            print("Invalid input. Please enter a number.")

    return communities[community_idx - 1]


def get_fact():
    community = get_community()
    fact = get_random_fact(community)

    if fact is None:
        return "No facts found for this community yet."

    return fact


if __name__ == "__main__":
    print(get_fact())