# Practical 11 – Demonstrate TD Learning (TD(0))
# [A] Single Episode

import numpy as np

# Define states and values
states = ["A", "B", "C", "Goal"]
V = {s: 0 for s in states}  # Initialize Values
V["Goal"] = 1               # Terminal state

# Parameters
alpha = 0.5
gamma = 1

# Simulated Episode: A -> B -> C -> Goal
episode = [("A","B"),("B","C"),("C","Goal")]
rewards = {("C","Goal"):1}

# Run TD(0) Updates
for (s,s_next) in episode:
    reward = rewards.get((s,s_next),0)
    td_error = reward + gamma * V[s_next] - V[s]
    V[s] += alpha * td_error

# Print final state values
print("TD(0) Updated Values:",V)

# Multiple epiodes

import numpy as np

# Define states and values
states = ["A","B","C","Goal"]
V = {s:0 for s in states}
V["Goal"] = 1

# Parameters
alpha = 0.1
gamma = 0.8
n_episodes = 5

# Simulated episode: A -> B -> C -> Goal
transitions = {"A":"B","B":"C","C":"Goal"}
rewards = {("C","Goal"):1}

for episode in range(n_episodes):

    state = "A"

    while state != "Goal":

        next_state = transitions[state]

        # Run TD(0) Updates
        reward = rewards.get((state,next_state),0)
        td_error = reward + gamma * V[next_state] - V[state]
        V[state] += alpha * td_error

        state = next_state

    print(V)

# Print final state values
print("TD(0) Updated Values:",n_episodes,":",V)

