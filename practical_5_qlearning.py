# 5 – Using Q-Learning and MDP on Grid Problem

import numpy as np
import random


grid_size = 4
goal_state = (3, 3)

actions = ['up', 'down', 'left', 'right']

action_map = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1)
}

print(action_map)

alpha = 0.1      # learning rate
gamma = 0.9      # discount factor
epsilon = 0.1    # exploration factor
episodes = 1000
theta = 1e-4

random.seed(0)
np.random.seed(0)


rewards = np.zeros((grid_size, grid_size))
rewards[goal_state] = 10

q_table = np.zeros((grid_size, grid_size, len(actions)))


value_table = np.zeros((grid_size, grid_size))


def get_next_state(state, action):

    row, col = state
    d_row, d_col = action_map[action]

    new_row = row + d_row
    new_col = col + d_col

    if 0 <= new_row < grid_size and 0 <= new_col < grid_size:
        return (new_row, new_col)
    else:
        return state


for episode in range(episodes):

    state = (0, 0)

    while state != goal_state:

        # epsilon greedy
        if random.uniform(0,1) < epsilon:
            action = random.choice(actions)
        else:
            action = actions[np.argmax(q_table[state[0], state[1]])]

        # next state
        next_state = get_next_state(state, action)

        reward = rewards[next_state]

        action_index = actions.index(action)

        best_next_q = np.max(q_table[next_state[0], next_state[1]])

        # Bellman Equation update
        q_table[state[0], state[1], action_index] = \
            q_table[state[0], state[1], action_index] + \
            alpha * (reward + gamma * best_next_q -
                     q_table[state[0], state[1], action_index])

        # Value update using Bellman influence
        state_values = []

        for a in actions:
            ns = get_next_state(state, a)
            val = rewards[ns] + gamma * np.max(q_table[ns[0], ns[1]])
            state_values.append(val)

        value_table[state] = max(state_values)

        state = next_state



policy = np.zeros((grid_size, grid_size), dtype=str)

for r in range(grid_size):
    for c in range(grid_size):

        state = (r, c)

        if state == goal_state:
            policy[state] = 'G'
            continue

        action_index = np.argmax(q_table[r, c])
        policy[state] = actions[action_index][0].upper()




print("\nQ-learning Q-Table:")
print(q_table)

print("\nValue Table (Updated with Bellman Influence):")
print(value_table)

print("\nOptimal Policy from Q-learning:")

for row in policy:
    print(" ".join(row))

