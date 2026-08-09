import random

def sumres(x, y):
    op_array = [(x + (y/random.randint(1, 10))), (x - (y/random.randint(1, 10)))]
    op_index = random.randint(0, 1)
    return op_array[op_index]
