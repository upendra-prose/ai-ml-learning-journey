# Day 4: Python first steps with Ravi's fruit basket
# Run it free in Google Colab: colab.research.google.com -> New notebook -> paste -> Shift+Enter

# 1. Our first sentence to the machine
print("Hello! I am learning AI/ML.")

# 2. Variables: a box with a name on it
name = "Ravi"
fruits_in_basket = 6
print(name, "has", fruits_in_basket, "fruits")

# 3. Lists: the basket itself
basket = ["mango", "apple", "mango", "banana", "apple", "mango"]
print("First fruit:", basket[0])
print("How many fruits:", len(basket))

# 4. Loops: pick up each fruit, one by one
for fruit in basket:
    print("Ravi picks up:", fruit)

# 5. Functions: teach the machine a job once, use it forever
def count_fruits(basket):
    counts = {}                      # an empty notebook page
    for fruit in basket:
        if fruit in counts:
            counts[fruit] = counts[fruit] + 1   # add one more tally mark
        else:
            counts[fruit] = 1                   # first time we see it
    return counts

print(count_fruits(basket))   # {'mango': 3, 'apple': 2, 'banana': 1}

# 6. Reading a small file: the basket written down on paper
import csv

with open("fruit_basket.csv") as f:
    rows = list(csv.DictReader(f))

fruits_from_file = [row["fruit"] for row in rows]
print("From the file:", count_fruits(fruits_from_file))

# Try it yourself: add "orange" to the basket and run again.
