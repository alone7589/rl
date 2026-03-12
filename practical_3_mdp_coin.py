import numpy as np

states = ['Start','Coin','Enemy']
actions = ['Go_Coin','Go_Enemy']

transition_rewards = {
    'Start':{'Go_Coin':10,'Go_Enemy':-5},
    'Coin':{},
    'Enemy':{}
}

transition_probs = {
    'Start':{'Go_Coin':{'Coin':1.0},'Go_Enemy':{'Enemy':1.0}},
    'Coin':{},
    'Enemy':{}
}

states,actions

transition_rewards

transition_probs

gamma = 0.9
theta = 0.001

value_function = {state:0 for state in states}
value_function

while True:

    delta = 0
    new_value_function = value_function.copy()

    for state in states:

        if state in ['Coin','Enemy']:
            continue

        state_values = []

        for action in actions:

            value = 0

            for next_state,prob in transition_probs[state][action].items():

                reward = transition_rewards[state][action]
                print(reward)
                print(prob)
                print(value_function[next_state])

                value += prob * (reward + gamma * value_function[next_state])
                print(value)

            state_values.append(value)
            print("s_v",state_values)

        new_value_function[state] = max(state_values)
        print("n_v_f",new_value_function)

        delta = max(delta,abs(new_value_function[state]-value_function[state]))

    value_function = new_value_function
    print("v_f",value_function)

    if delta < theta:
        break

value_function

policy = {}

for state in states:

    if state in ['Coin','Enemy']:
        policy[state] = 'T'
        continue

    action_values = {}

    for action in actions:

        value = 0

        for next_state,prob in transition_probs[state][action].items():

            reward = transition_rewards[state][action]

            value += prob * (reward + gamma * value_function[next_state])

        action_values[action] = value

    policy[state] = max(action_values,key=action_values.get)

print("Optimal value Function:",value_function)
print("Optimal policy:",policy)

# animation



