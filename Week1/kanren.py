from kanren import Relation, facts, run, var
from kanren.core import lall

# parent = Relation()

# facts(parent, 
#     ("Alice", "Bob"),
#     ("Bob", "Charlie"),
#     ("Bob", "David"))

# x = var()
 
# print(run(0, x, parent("Bob", x))) 

parent = Relation()
facts(parent,
    ("alice", "bob"),
    ("bob", "charlie"))

def grandparent(x, z):
    y = var()
    return lall(
        parent(x, y),
        parent(y, z)
    )
    # lall is essentially a logical AND over several goals. parent(x, y), parent(y, z) )
x = var()
print(run(0, x, grandparent("alice", x)))

