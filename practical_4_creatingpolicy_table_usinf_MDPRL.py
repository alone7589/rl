# Demonstrate RL on 4*4 grid usin g MDP and Q learning and make value table.....here use till value table code



import numpy as np

grid_size=4
goal_state=(3,3)
actions=['up','down','left','right']
action_map={'up':(-1,0),'down':(1,0),'left':(0,-1),'right':(0,1)}


gamma=0.9
theta=1e-4
rewards=np.zeros((grid_size,grid_size))
rewards[goal_state]=10

#Helper Function
def get_next_state(state,action):
  r,c=state
  dr,dc=action_map[action]
  new_r,new_c=r+dr,c+dc
  if 0<=new_r<grid_size and 0<=new_c<grid_size:
    return (new_r,new_c)
  return state #If not in bound,stay in same size

value_table=np.zeros((grid_size,grid_size))


value_table

while True:
  delta=0
  new_value_table=np.copy(value_table)
  for r in range(grid_size):
    for c in range(grid_size):
      state=(r,c)
      if state==goal_state:
        continue # skip goal state

      # calc the value of the state using the bellmans eqn
      state_values=[]
      for action in actions:
        next_state=get_next_state(state,action)
        reward=rewards[next_state]
        state_values.append(reward+gamma*value_table[next_state])

     # Update the value table
      new_value_table[state]=max(state_values)
      delta=max(delta,abs(new_value_table[state]-value_table[state]))

  value_table=new_value_table
  if delta<theta:
    break

print('optimal value table:')
print(value_table)

# Demonstrate RL on 4*4 grid usin g MDP and Q learning and make policy table.....here use full code

import numpy as np

grid_size=4
goal_state=(3,3)
actions=['up','down','left','right']
action_map={'up':(-1,0),'down':(1,0),'left':(0,-1),'right':(0,1)}


gamma=0.9
theta=1e-4
rewards=np.zeros((grid_size,grid_size))
rewards[goal_state]=10

#Helper Function
def get_next_state(state,action):
  r,c=state
  dr,dc=action_map[action]
  new_r,new_c=r+dr,c+dc
  if 0<=new_r<grid_size and 0<=new_c<grid_size:
    return (new_r,new_c)
  return state #If not in bound,stay in same size

value_table=np.zeros((grid_size,grid_size))


value_table

while True:
  delta=0
  new_value_table=np.copy(value_table)
  for r in range(grid_size):
    for c in range(grid_size):
      state=(r,c)
      if state==goal_state:
        continue # skip goal state

      # calc the value of the state using the bellmans eqn
      state_values=[]
      for action in actions:
        next_state=get_next_state(state,action)
        reward=rewards[next_state]
        state_values.append(reward+gamma*value_table[next_state])

     # Update the value table
      new_value_table[state]=max(state_values)
      delta=max(delta,abs(new_value_table[state]-value_table[state]))

  value_table=new_value_table
  if delta<theta:
    break



print('optimal value table:')
print(value_table)

policy = np.zeros((grid_size, grid_size), dtype=str)

for r in range(grid_size):
    for c in range(grid_size):
        state = (r, c)

        if state == goal_state:
            policy[state] = 'G'
            continue  # skip goal state

        best_action = None
        best_value = float('-inf')

        for action in actions:
            next_state = get_next_state(state, action)
            reward = rewards[next_state]
            value = reward + gamma * value_table[next_state]

            if value > best_value:
                best_value = value
                best_action = action

        policy[state] = best_action[0].upper()


print("\n Optimal Policy:")
for row in policy:
  print(' '.join(row))

