import matplotlib.pyplot as plt
import numpy as np

# Data
q = np.array([0, 184000])
p = 23 - 0.000125 * q

# Plot
plt.figure(figsize=(8, 6))
plt.plot(q, p, color='blue', linewidth=2, label='Demand Curve')

# Labels and Intercepts
plt.text(0, 23, ' $23 (y-intercept)', verticalalignment='bottom', fontweight='bold')
plt.text(184000, 0, ' 184,000 (x-intercept)', verticalalignment='bottom', fontweight='bold')
plt.annotate('Slope = -0.000125', xy=(92000, 11.5), xytext=(110000, 15),
             arrowprops=dict(facecolor='black', shrink=0.05))

# Formatting
plt.title('Demand for Iced Coffee in Chapel Hill')
plt.xlabel('Quantity (q)')
plt.ylabel('Price (p)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.xlim(0, 200000)
plt.ylim(0, 25)
plt.axhline(0, color='black',linewidth=1)
plt.axvline(0, color='black',linewidth=1)

plt.show()