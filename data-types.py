# --- Simple (immutable) ---
age = 25             # int
pi = 3.14            # float
name = "Alice"       # str
is_active = True     # bool

# --- Complex (mutable / immutable) ---
fruits = ["apple", "banana"]     # list, mutable
coords = (10, 20)                # tuple, immutable
person = {"name": "Bob"}         # dict, mutable
unique = {1, 2, 3}               # set, mutable
frozen = frozenset([4, 5, 6])    # frozenset, immutable

# Assignments
x = 42
y = "Hello"
print(type(x), type(y))
