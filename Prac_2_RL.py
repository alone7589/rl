# Creating q-table and setting optimal path using q-learning on 4*4 grid

import numpy as np
import random

grid_size=4
goal_state=(3,3)
actions=['up' ,'down','left','right']
action_map={'up':(-1,0),'down':(1,0),'left':(0,-1),'right':(0,1)}



alpha=0.1
gamma=0.9
epsilon=0.1
episodes=1000

q_table=np.zeros((grid_size,grid_size,len(actions)))

q_table

#Helper function
def get_next_state(state,action):
  r,c=state
  dr,dc=action_map[action]
  new_r,new_c=r+dr,c+dc
  if 0<=new_r<grid_size and 0<=new_c<grid_size:
    return (new_r,new_c)
  return state # if out of bounds,stay in  the same state

def get_reward(state):
  return 10 if state==goal_state else 0

#Q-Learning Algo
for episode in range(episodes):
  state=(0,0)
  while state!=goal_state:
    if random.uniform(0,1)<epsilon:
      action=random.choice(actions) # explore
    else:
      action=actions[np.argmax(q_table[state[0],state[1]])] # exploit

#take action
    next_state=get_next_state(state,action)
    reward=get_reward(next_state)
 #update Q-value
    action_index=actions.index(action)
    best_next_q=np.max(q_table[next_state[0],next_state[1]])
    q_table[state[0],state[1],action_index] += alpha *(
        reward+gamma *best_next_q- q_table[state[0],state[1],action_index] # Bellman's Equation
    )

    state=next_state

print("Trained Q-Table")
print(q_table)

# TEST THE AGENT
state=(0,0)
path=[state]
while state!=goal_state:
  action=actions[np.argmax(q_table[state[0],state[1]])]
  state=get_next_state(state,action)
  path.append(state)

print(path)

