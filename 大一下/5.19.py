import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0,20,200)
y1 = x**2
y2 = np.cox(x)

plt.plot(x,y1,label="tuli")
plt.plot(x,y2)
plt.title("标题y=sin(x)")
plt.xlabel("x轴")
plt.ylabel("y轴")

plt.legend()

plt.grid(True)

plt.show
