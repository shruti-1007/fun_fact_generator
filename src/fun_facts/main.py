import random
from .core.facts import fun_facts
from .core.communities import communities

def get_community():
    community_idx=100
    while (community_idx >len(communities) or community_idx < 1):
        try:
                     community_idx = int(input("Choose a community:" \
                 "\n1. Newar" \
                 "\n2. Tamang" \
                 "\n3. Tharu " \
                     "\n4. Rai" \
                         "\n5. Random\n"))
        except ValueError:
                      print("Invalid input")
         
        
    return communities[community_idx-1]
     
def get_random_fact(community):
       if(community=="random"):
        community = random.choice(communities[:-1])
       return random.choice(fun_facts[community])
       

def get_fact():
    community = get_community()
    fact = get_random_fact(community)
    return fact
            
        
if __name__ == "__main__":
    print(get_fact())





