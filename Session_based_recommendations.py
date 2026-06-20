import numpy as np
import pandas as pd
import random
 
# 1. Simulate session data (user clicks per session)
sessions = ['Session1', 'Session2', 'Session3', 'Session4', 'Session5']
items = ['Item1', 'Item2', 'Item3', 'Item4', 'Item5']
data = []
 
for session in sessions:
    # Randomly pick 3 items per session
    clicked_items = random.sample(items, 3)
    for item in clicked_items:
        data.append([session, item])
 
# Create DataFrame
df = pd.DataFrame(data, columns=['Session', 'Item'])
 
# 2. Implement a simple session-based recommendation system
def recommend_next_item(session, df, top_n=1):
    # Get last clicked item for the session
    last_clicked_item = df[df['Session'] == session].iloc[-1]['Item']
    
    # Find other items clicked in the same session
    other_items = df[df['Session'] == session]['Item'].values
    recommendations = [item for item in items if item not in other_items]
    
    return recommendations[:top_n]
 
# 3. Recommend next item for Session1
session = 'Session1'
recommended_items = recommend_next_item(session, df)
print(f"Recommended next item for {session}: {recommended_items[0]}")