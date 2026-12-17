d = {"x": 5, "y": 10, "z": 15}

for key in d:
    if d[key] > 5:
        d[key] = d[key] + 5

print(d)
