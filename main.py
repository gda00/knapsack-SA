import math
import random

def bitflip(output):
    index = random.randint(0, len(output) - 1)

    if output[index] == 0:
        output[index] = 1
    else:
        output[index] = 0

    return output

def current_weight(knapsack, state):
    total_weight = 0

    for index, item in enumerate(knapsack):
        if state[index] == 1:
            total_weight += item["weight"]

    return total_weight

def current_value(state, knapsack):
    total_value = 0

    for index, item in enumerate(knapsack):
        if state[index] == 1:
            total_value += item["value"]

    return total_value

def solve(knapsack, t0, b, alpha, tmin, output):
    current_state = output

    while t0 > tmin:
        explorer = 0

        while explorer < pow(2, len(current_state)/4):

            next_state = bitflip(current_state)

            current_state_value = current_value(current_state, knapsack)
            next_state_value = current_value(next_state, knapsack)

            delta = next_state_value - current_state_value

            next_state_weight = current_weight(next_state, knapsack)

            if delta >= 0 & next_state_weight <= b:
                current_state = next_state

            else:
                dice = random.random()
                probability = math.exp(delta/t0)
                if dice < probability:
                    current_state = next_state

            explorer += 1

        t0 = t0*alpha

        output = current_state

    return output

def main():

    knapsack = [{"weight": 15, "value": 9},
                {"weight": 2, "value": 1},
                {"weight": 5, "value": 15},
                {"weight": 7, "value": 42},
                {"weight": 11, "value": 67},]

    b = 25
    t0 = 0
    tmin = 1
    alpha = 0.55
    output = []

    random.seed(67)

    for item in knapsack:
        t0 += item["weight"]
        output.append(0)

    print(f"Best Solution found: {solve(knapsack, t0, b, alpha, tmin, output)}")

if __name__ == '__main__':

    main()