import random

# 1. Random integer between 1 and 10 (inclusive)
num_int = random.randint(1, 10)

# 2. Random float between 0.0 (inclusive) and 1.0 (exclusive)
num_float = random.random()

# 3. Random float within a specific range
num_uniform = random.uniform(2.5, 10.0)

# 4. Random integer with a step (e.g., even numbers from 0 to 8)
num_step = random.randrange(0, 232, 9)