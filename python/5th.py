import numpy as np

code1 = np.array([1, -1, 1, -1])  
code2 = np.array([1, 1, -1, -1])  
bit1 = 1                          
bit2 = -1                          

tx = bit1 * code1 + bit2 * code2   
print("Sent signal      :", tx)
print("User 1 recovered :", np.sign(tx @ code1 / 4))
print("User 2 recovered :", np.sign(tx @ code2 / 4))
