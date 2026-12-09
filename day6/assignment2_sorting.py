"""Sorting with key functions."""

trainees = [
    {"name": "Charlie", "score": 78, "city": "Mumbai"},
    {"name": "Alice", "score": 92, "city": "Chennai"},
    {"name": "Bob", "score": 55, "city": "Chennai"},
    {"name": "Diana", "score": 92, "city": "Bangalore"},
    {"name": "Eve", "score": 67, "city": "Mumbai"},
]

# Sort by score descending.
trainees.sort(key=lambda t: t["score"], reverse=True)
print("By score:", trainees)

# Sort alphabetically without modifying the original.
by_name = sorted(trainees, key=lambda t: t["name"])
print("By name:", by_name)
print("Original:", trainees)

# Sort by score descending and name ascending.
by_score = sorted(trainees, key=lambda t: (-t["score"], t["name"]))
print("By score and name:", by_score)

# Sort by city and score.
by_city = sorted(trainees, key=lambda t: (t["city"], -t["score"]))
print("By city and score:", by_city)

# Build leaderboard.
leaderboard = [
    f"Rank {i}: {t['name']} -- {t['score']} ({t['city']})"
    for i, t in enumerate(by_score, start=1)
]

print("\nLeaderboard:")
for line in leaderboard:
    print(line)

# Reflection:
# sort() is useful when the original order is no longer needed.
# sorted() is useful when we need a sorted report while
# preserving the original list.
