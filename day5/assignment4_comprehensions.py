"""Comprehension exercises."""

trainees = [
    {"name": " priya ", "score": 88, "enrolled": True, "city": "Chennai"},
    {"name": "RAHUL", "score": 54, "enrolled": True, "city": "Bangalore"},
    {"name": " Sneha", "score": 91, "enrolled": False, "city": "Chennai"},
    {"name": "arjun", "score": 73, "enrolled": True, "city": "Mumbai"},
    {"name": " MEERA ", "score": 47, "enrolled": True, "city": "Chennai"},
]

# Loop version:
# names = []
# for t in trainees:
#     names.append(t["name"].strip().title())

names = [t["name"].strip().title() for t in trainees]

# Loop version:
# scores = []
# for t in trainees:
#     if t["enrolled"]:
#         scores.append(t["score"])

scores = [t["score"] for t in trainees if t["enrolled"]]

# Loop version:
# passing = {}
# for t in trainees:
#     if t["enrolled"] and t["score"] >= 60:
#         passing[t["name"].strip().title()] = t["score"]

passing = {
    t["name"].strip().title(): t["score"]
    for t in trainees
    if t["enrolled"] and t["score"] >= 60
}

# Loop version:
# cities = set()
# for t in trainees:
#     if t["enrolled"]:
#         cities.add(t["city"])

cities = {t["city"] for t in trainees if t["enrolled"]}

# Loop version:
# results = []
# for t in trainees:
#     if t["enrolled"]:
#         status = "PASS" if t["score"] >= 60 else "FAIL"
#         results.append((t["name"].strip().title(), status))

results = [
    (t["name"].strip().title(), "PASS" if t["score"] >= 60 else "FAIL")
    for t in trainees
    if t["enrolled"]
]

print(names)
print(scores)
print(passing)
print(cities)
print(results)


# Loop version:
# total = 0
# for t in trainees:
#     if t["enrolled"]:
#         total += t["score"]

total = sum(t["score"] for t in trainees if t["enrolled"])

# Loop version:
# passed = 0
# for t in trainees:
#     if t["enrolled"] and t["score"] >= 60:
#         passed += 1

passed = sum(1 for t in trainees if t["enrolled"] and t["score"] >= 60)

# Loop version:
# count = 0
# for t in trainees:
#     if t["enrolled"]:
#         count += 1
# average = total / count if count else 0.0

average = total / sum(1 for t in trainees if t["enrolled"]) if scores else 0.0

# Loop version:
# all_long = True
# for t in trainees:
#     if t["enrolled"] and len(t["name"].strip()) <= 3:
#         all_long = False
#         break

all_long = all(len(t["name"].strip()) > 3 for t in trainees if t["enrolled"])

# Loop version:
# any_high = False
# for t in trainees:
#     if t["enrolled"] and t["score"] >= 90:
#         any_high = True
#         break

any_high = any(t["score"] >= 90 for t in trainees if t["enrolled"])

print("Total:", total)
print("Passed:", passed)
print("Average:", average)
print("All names longer than 3:", all_long)
print("Any score above or equal to 90:", any_high)


# List comprehension is suitable for simple filtering and transformation.
sentence = "the quick brown fox jumps over the lazy dog"
words = [word.upper() for word in sentence.split() if len(word) > 4]
print(words)

# Dictionary comprehension is suitable for mapping names to results.
certificates = {
    t["name"].strip().title(): "certificate" if t["score"] >= 60 else "remediation"
    for t in trainees
    if t["enrolled"]
}
print(certificates)

# Nested comprehension is suitable for flattening simple lists.
data = [
    {"name": "Alice", "modules": ["Git", "Python"]},
    {"name": "Bob", "modules": ["Git", "Agile"]},
]

pairs = [(t["name"], module) for t in data for module in t["modules"]]
print(pairs)

# Reflection:
# A list comprehension is useful when the results need to be reused.
# A generator expression saves memory when processing large datasets once.
