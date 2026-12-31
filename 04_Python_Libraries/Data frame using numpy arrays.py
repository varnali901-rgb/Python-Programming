import numpy as np 
import pandas as pd 
AI = np.array([85, 90, 78, 92, 88]) 
Maths = np.array([80, 75, 89, 95, 82]) 
Physics = np.array([88, 84, 76, 90, 86]) 
# Create DataFrame 
df = pd.DataFrame([AI, Maths, Physics],  
                  index = ['Amit', 'Riya', 'Neha'], 
                 columns = ["Col1", "Col2", "Col3","Col4","Col5"]) 
print(df)
