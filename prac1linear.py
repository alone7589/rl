# implementation of Q-learning with bellman equation in linear grid environment

import numpy as np

n_states=5
actions=[0,1]
rewards=[-1,-1,-1,-1,10]
goal_state=4
alpha=0.1
gamma=0.9
epsilon=0.1


q_table=np.zeros((n_states,len(actions)))

q_table

n_episodes=1000
for episodes in range(n_episodes):
  state=0
  while state !=goal_state:
    if np.random.rand()<epsilon:
      action=np.random.choice(actions)
    else:
      action=np.argmax(q_table[state])

    new_state=state+1 if action==1 else max(0,state-1)
    reward=rewards[new_state]

    q_table[state,action] += alpha *(
        reward+gamma *np.max(q_table[new_state]-q_table[state,action])
    )
    state=new_state

q_table

# creating a policy
state=0
path=[state]
while state !=goal_state:
  action=np.argmax(q_table[state])
  state=state+1 if action==1 else max(0,state-1)
  path.append(state)

print("Policy is",path)



# Alternative

import numpy as np


rewards = [-1, -1, -1, -1, 10]
q_table = np.zeros((5, 2))

# Training
for _ in range(1000):
    s = 0
    while s != 4:
        a = np.random.choice([0,1]) if np.random.rand() < 0.1 else np.argmax(q_table[s])
        ns = s+1 if a==1 else max(0, s-1)
        q_table[s,a] += 0.1 * (rewards[ns] + 0.9 * np.max(q_table[ns]) - q_table[s,a])  # Bellman
        s = ns

# Policy
s, path = 0, [0]
while s != 4:
    s = s+1 if np.argmax(q_table[s])==1 else max(0, s-1)
    path.append(s)

print("Path:", path)

