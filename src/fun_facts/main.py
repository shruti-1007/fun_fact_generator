
from .database.operations import (
    get_random_fact,
    get_all_communities,
    get_all_categories,
    get_random_fact_by_category
)
from .database.initialize import initialize_database

def get_browsing_option():
    while True:
        print("\nWelcome to Nepal's Cultural Archive!")
        print("\nWhat would you like to explore?")
        print("1. Browse by community")
        print("2. Browse by category")
        print("3. Random fact")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice in [1, 2, 3]:
                return choice

            print("Please choose 1, 2, or 3.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_selection(options, label):
    while True:
        print(f"\nChoose a {label}:")

        for idx, option in enumerate(options, start=1):
            print(f"{idx}. {option}")

        try:
            choice = int(input("Enter your choice: "))

            if 1 <= choice <= len(options):
                return options[choice - 1]

            print(f"Choose a number between 1 and {len(options)}.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_fact():
    option = get_browsing_option()

    if option == 1:
        communities = get_all_communities()
        community = get_selection(communities, "community")
        fact = get_random_fact(community)

    elif option == 2:
        categories = get_all_categories()
        category = get_selection(categories, "category")
        fact = get_random_fact_by_category(category)

    else:
        fact = get_random_fact("random")

    if fact is None:
        return "No facts found for this selection yet."

    return fact


if __name__ == "__main__":
    initialize_database()

    while True:
        print("\n" + get_fact())

        again = input(
            "\nWould you like to explore another fact? (y/n): "
        ).strip().lower()

        if again != "y":
            print("\nThank you for exploring Nepal's Cultural Archive!")
            break