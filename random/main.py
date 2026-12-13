import random

# Import Python's built-in random module.

# ============================================================
# 1. RANDOM NUMBERS
# ============================================================

# random.random()
# Returns a floating-point number from 0.0 (included) up to 1.0 (not included).
print("random():", random.random())

# random.randint(a, b)
# Returns an integer from a to b. BOTH endpoints are included.
print("randint(1, 10):", random.randint(1, 10))

# random.randrange(start, stop, step)
# Works like range(), but chooses one random value from that range.
# The stop value is NOT included.
print("randrange(1, 10):", random.randrange(1, 10))
print("randrange(0, 20, 2):", random.randrange(0, 20, 2))  # Even numbers

# random.uniform(a, b)
# Returns a floating-point number between a and b.
print("uniform(1, 5):", random.uniform(1, 5))

# ============================================================
# 2. CHOOSING RANDOM ITEMS
# ============================================================

colours = ["red", "blue", "green", "yellow"]

# random.choice(sequence)
# Selects ONE random item from a non-empty sequence (such as a list or tuple).
print("choice():", random.choice(colours))

# random.choices(population, k)
# Selects k items. The same item CAN be selected more than once.
print("choices():", random.choices(colours, k=3))

# random.sample(population, k)
# Selects k unique items. An item cannot be selected more than once.
# k cannot be greater than the number of available items.
print("sample():", random.sample(colours, k=2))

# ============================================================
# 3. SHUFFLING A LIST
# ============================================================

numbers = [1, 2, 3, 4, 5]

# random.shuffle(list)
# Changes the original list by putting its items in random order.
# It does not return a new shuffled list; it returns None.
random.shuffle(numbers)
print("Shuffled list:", numbers)

# ============================================================
# 4. RANDOM NUMBERS WITH WEIGHTS
# ============================================================

# The weights argument gives each item a relative chance of being selected.
# Here, "common" is more likely than "rare".
items = ["common", "uncommon", "rare"]
print("Weighted choices:", random.choices(items, weights=[70, 25, 5], k=10))

# cum_weights is an alternative to weights.
# It contains cumulative weights: [70, 70+25, 70+25+5].
print("Cumulative weights:", random.choices(items, cum_weights=[70, 95, 100], k=10))

# ============================================================
# 5. MAKING RANDOM RESULTS REPEATABLE
# ============================================================

# random.seed(value)
# Sets the starting point for the random-number generator.
# The same seed and same sequence of random calls produce the same results.
random.seed(10)
print("First result with seed 10:", random.randint(1, 100))

random.seed(10)
print("Same result after resetting seed:", random.randint(1, 100))

# In normal games and programs, you usually do not need to set a seed.
# A fixed seed is useful when testing or debugging a program.

# ============================================================
# 6. SAVING AND RESTORING RANDOM GENERATOR STATE
# ============================================================

print("\n6. RANDOM GENERATOR STATE")

# getstate() saves the current internal state of the generator.
random.seed(25)
saved_state = random.getstate()
first_value = random.randint(1, 100)

# setstate(state) restores a state saved earlier with getstate().
random.setstate(saved_state)
same_value = random.randint(1, 100)

print("First value:", first_value)
print("Value after restoring state:", same_value)
print("The two values are the same:", first_value == same_value)

# ============================================================
# 7. RANDOM BITS AND BYTES
# ============================================================

# getrandbits(k)
# Returns a non-negative integer containing k random bits.
print("getrandbits(8):", random.getrandbits(8))

# randbytes(n)
# Returns n random bytes. Available in modern Python versions.
# These bytes are NOT for passwords or security tokens.
print("randbytes(4):", random.randbytes(4))
