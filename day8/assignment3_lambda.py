"""Lambda expression exercises."""

STUDENTS = [
    {"name": "Alice", "grade": "A", "score": 92, "city": "Chennai"},
    {"name": "Bob", "grade": "C", "score": 55, "city": "Mumbai"},
    {"name": "Charlie", "grade": "B", "score": 78, "city": "Chennai"},
    {"name": "Diana", "grade": "A", "score": 88, "city": "Bangalore"},
    {"name": "Eve", "grade": "D", "score": 42, "city": "Mumbai"},
    {"name": "Frank", "grade": "B", "score": 85, "city": "Chennai"},
]

# 1. Sort by score.
print("By score:")
for s in sorted(STUDENTS, key=lambda s: s["score"], reverse=True):
    print(s["name"], s["score"])

# 2. Sort by city and score.
print("By city:")
for s in sorted(STUDENTS, key=lambda s: (s["city"], -s["score"])):
    print(s["city"], s["name"], s["score"])

# 3. Highest and lowest scores.
print("Highest:", max(STUDENTS, key=lambda s: s["score"]))
print("Lowest:", min(STUDENTS, key=lambda s: s["score"]))

# 4. Filter grades A and B.
print(list(filter(lambda s: s["grade"] in {"A", "B"}, STUDENTS)))

# 5. Format records using map.
print(
    list(
        map(
            lambda s: f"{s['name']}: {s['score']} ({s['grade']})",
            sorted(STUDENTS, key=lambda s: s["name"]),
        )
    )
)

# Reflection:
# sorted() creates a new sorted list.
# sort() modifies the original list.
# sorted() is better when the original order must be preserved.
