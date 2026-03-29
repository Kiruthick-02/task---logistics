import pandas as pd

# Step 1: Read CSV
df = pd.read_csv('input.csv')

# Step 2: Convert Priority to numeric for sorting
priority_map = {'High': 1, 'Medium': 2, 'Low': 3}
df['PriorityValue'] = df['Delivery Priority'].map(priority_map)

# Step 3: Sort by Priority and Distance
df = df.sort_values(by=['PriorityValue', 'Distance from warehouse'])

# Step 4: Assign to 3 agents (balance distance)
agents = {
    'Agent_1': {'tasks': [], 'distance': 0},
    'Agent_2': {'tasks': [], 'distance': 0},
    'Agent_3': {'tasks': [], 'distance': 0}
}

for _, row in df.iterrows():
    # pick agent with minimum current distance
    min_agent = min(agents, key=lambda x: agents[x]['distance'])
    
    agents[min_agent]['tasks'].append(row['Location ID'])
    agents[min_agent]['distance'] += row['Distance from warehouse']

# Step 5: Prepare output
output = []

for agent, data in agents.items():
    for loc in data['tasks']:
        output.append([agent, loc])
        
# Save assignment file
output_df = pd.DataFrame(output, columns=['Agent', 'Location ID'])
output_df.to_csv('output.csv', index=False)

# Print summary
print("Delivery Plan:\n")
for agent, data in agents.items():
    print(f"{agent}: {data['tasks']} | Total Distance: {data['distance']}")