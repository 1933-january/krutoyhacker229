import random

def random_generator():
    for _ in range(10):
        yield random.randint(1, 100)
        
numbers = list(random_generator())
print(numbers)