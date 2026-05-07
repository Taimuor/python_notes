# ============================================================
#  PYTHON LEARNING NOTES — Taimoor Qureshi
#  Topics: Data Types, Conditionals, Loops, Functions
# ============================================================


# ── 1. DATA TYPES ────────────────────────────────────────────

items = ["a", "b"]      # list  → editable collection
fixed = (1, 2, 3)       # tuple → locked collection
info  = {"k": "v"}      # dict  → labeled collection


# ── 2. CONDITIONALS ──────────────────────────────────────────
#
#  if   → checks a condition; True = run this block
#  elif → check another condition (only if previous ones failed)
#  else → "if everything above failed, do this"

score = 75

if score >= 90:
    print("Grade: A")
elif score >= 60:
    print("Grade: B")
else:
    print("Grade: F")


# ── 3. INDENTATION ───────────────────────────────────────────
#
#  city           → 0 spaces  (nobody's boss)
#    building     → 4 spaces  (inside city)
#      floor      → 8 spaces  (inside building)
#        room     → 12 spaces (inside floor)
#
#  Python uses 4 spaces per level — NEVER mix tabs and spaces.


# ── 4. FOR LOOP ──────────────────────────────────────────────
#  "Do this N times" — like eating 3 biscuits

name = "Ahmed"
for letter in name:
    print(letter)           # prints each letter one by one

groceries = ["Milk", "Eggs", "Bread"]

for item in groceries:          # BOSS instruction
    print("Buying:", item)      # WORKER task (4 spaces inside)
print("Shopping done!")         # outside loop — runs ONCE

# Output:
# Buying: Milk   ← loop runs, item = "Milk"
# Buying: Eggs   ← loop runs, item = "Eggs"
# Buying: Bread  ← loop runs, item = "Bread"
# Shopping done! ← loop finished, now this runs ONCE


# ── 5. RANGE() ───────────────────────────────────────────────
#  range() NEVER reaches the stop number.
#  If you want 5, write range(6).
#
#  range(5)         → 0 1 2 3 4        (timer from 0)
#  range(1, 6)      → 1 2 3 4 5        (gates 1 to 5)
#  range(1, 12, 2)  → 1 3 5 7 9 11     (every 2nd stair)
#  range(1, 12, 3)  → 1 4 7 10         (bus skipping 2 stops)

for i in range(5):
    print(i)            # 0, 1, 2, 3, 4

for i in range(1, 6):
    print(i)            # 1, 2, 3, 4, 5

for i in range(1, 12, 2):      # step = 2
    print(i)            # 1, 3, 5, 7, 9, 11


# ── 6. WHILE LOOP ────────────────────────────────────────────
#  "Do this until I say stop" — like eating biscuits while hungry
#
#  Condition True  → still hungry
#  Condition False → full, stop eating
#  Increment       → each bite counts
#  Infinite loop   → bottomless hunger (avoid this!)
#  Else            → "Done eating!" announcement
#  Do While idea   → always take at least one bite

hungry = True
bites  = 0

while hungry:
    bites += 1              # increment — each bite counts
    print(f"Bite #{bites}")
    if bites >= 5:
        hungry = False      # condition becomes False → stop
else:
    print("Done eating!")   # runs once when loop ends naturally

# Infinite loop example (DO NOT run without a break):
# while True:
#     print("still hungry")   # runs forever!


# ── 7. FUNCTIONS ─────────────────────────────────────────────
#  A function is a reusable block — write once, call many times.

def greet_customer(name, order):
    print("Hello " + name + "!")
    print("Your order: " + order + " is being prepared.")
    print("Thank you for visiting!")

greet_customer("Ahmed", "large pizza")
greet_customer("Sara",  "pasta")
greet_customer("Ali",   "burger")


# ── 8. BUILT-IN FUNCTIONS ────────────────────────────────────

sample = [3, 7, 1, 9, 2]

print(sample)           # shows output
print(len(sample))      # 5      — counts length
print(max(sample))      # 9      — finds biggest
print(min(sample))      # 1      — finds smallest
print(type(sample))     # <class 'list'> — tells data type
