import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 1001, 10)                
p1 = -30 - 35*np.log10(np.maximum(x, 1))          
p2 = -30 - 35*np.log10(np.maximum(1000 - x, 1))   
H, serving = 5, 1                         

for i in range(len(x)):
    if serving == 1 and p2[i] > p1[i] + H:
        serving = 2
        print(f"Handoff BS1 -> BS2 at {x[i]} m")
        break

plt.plot(x, p1, label="BS1"); plt.plot(x, p2, label="BS2")
plt.xlabel("Distance (m)"); plt.ylabel("Signal (dBm)"); plt.legend(); plt.show()
