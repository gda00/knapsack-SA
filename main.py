import math
import random
import json

def load_data(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)

def bitflip(state, value, weight, knapsack, unflip):

    if unflip == -1:
        index = random.randint(0, len(state) - 1)
    else:
        index = unflip

    if state[index] == 0:
        state[index] = 1
        value = value + knapsack[index]["value"]
        weight = weight + knapsack[index]["weight"]
    else:
        state[index] = 0
        value = value - knapsack[index]["value"]
        weight = weight - knapsack[index]["weight"]

    return state, value, weight, index

def metrics(state, knapsack):
    total_value = 0
    total_weight = 0

    for index, item in enumerate(knapsack):
        if state[index] == 1:
            total_value += item["value"]
            total_weight += item["weight"]

    return total_value, total_weight

def solve(knapsack, t0, b, alpha, tmin, output, config):
    viable_neighbourhood = len(knapsack)*config['trials_per_temp']
    current_state = output
    best_state = current_state
    best_value = 0

    while t0 > tmin:
        neighbourhood = 0
        current_value, current_weight = metrics(current_state, knapsack)

        while neighbourhood < viable_neighbourhood:
            next_state, next_value, next_weight, flipped_index = bitflip(current_state, current_value, current_weight, knapsack, -1)

            delta = next_value - current_value

            if delta >= 0 and next_weight <= b:
                if best_value < next_value:
                    best_state = next_state.copy()
                    best_value = next_value

                current_state = next_state
                current_value = next_value
                current_weight = next_weight

            else:
                if next_weight <= b:
                    if random.random() < math.exp(delta/t0):
                        current_state = next_state
                        current_value = next_value
                        current_weight = next_weight
                    else:
                        bitflip(current_state, current_value, current_weight, knapsack, flipped_index)
                else:
                    bitflip(current_state, current_value, current_weight, knapsack, flipped_index)

            neighbourhood += 1

        t0 = t0*alpha

        output = best_state

    return output

def main():
    all_configs = load_data('config_sa.json')

    tag = 'big'
    config = all_configs[tag]

    knapsack = load_data(config['file'])

    b = config['capacity']
    tmin = config['tmin']
    alpha = config['alpha']

    output = []
    total_value = 0

    random.seed(config['seed'])

    for item in knapsack:
        total_value += item["value"]
        output.append(0)

    t0 = total_value/len(knapsack)

    solution = solve(knapsack, t0, b, alpha, tmin, output, config)
    print(f"Best Solution found: {solution}")
    print(f"Best Value and Weight: {metrics(solution, knapsack)}")

if __name__ == '__main__':
    main()