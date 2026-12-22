
from src.fun_facts.database.operations import (
    create_table,
    add_community,
    add_category,
    add_fact,
    assign_community,
    assign_category,
    get_random_fact,
    get_random_fact_by_category
)

# 1. Create database tables
create_table()
print("Tables created!")

# 2. Insert communities
communities = ["Newar", "Tamang", "Tharu", "Rai"]

for community in communities:
    add_community(community)

print("Communities added!")

# 3. Insert categories
categories = [
    "Festivals & Celebrations",
    "Traditions & Customs",
    "Food & Cuisine",
    "Languages & Literature",
    "Art, Architecture & Crafts",
    "Folklore & Stories",
    "Historical Heritage",
    "Music & Dance"
]

for category in categories:
    add_category(category)

print("Categories added!")

# 4. Insert a sample fact
fact_id = add_fact(
    fact="Indra Jatra is an important festival celebrated by the Newar community.",
    scope="community",
    source="Add your verified source here"
)

print(f"Fact added with ID: {fact_id}")

# 5. Associate the fact with a community
assign_community(fact_id, "Newar")

# 6. Associate the fact with a category
assign_category(fact_id, "Festivals & Celebrations")

print("Fact successfully associated with its community and category!")

print(get_random_fact("Newar"))
print(get_random_fact_by_category("Festivals & Celebrations"))
