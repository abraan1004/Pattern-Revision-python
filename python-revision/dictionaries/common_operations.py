d = {"a": 10, "b": 20}

print(d["a"])           # Access an existing key
print(d.get("c"))       # Missing key returns None
print(d.get("c", 0))    # Missing key returns 0

d["c"] = 30             # Add a new key
d["a"] = 15             # Update an existing key
removed = d.pop("b")    # Remove key and get its value

print(d)
print("Removed value:", removed)
print("a" in d)         # Checks keys
print(30 in d.values()) # Checks values
