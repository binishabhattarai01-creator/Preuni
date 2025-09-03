# AUTO-INSTALL if missing
import os
try:
    import numpy as np
    import matplotlib.pyplot as plt
except ImportError:
    os.system("pip install numpy matplotlib")
    import numpy as np
    import matplotlib.pyplot as plt

# ========== ACTIVATION FUNCTIONS ==========

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def tanh(z):
    return np.tanh(z)

def relu(z):
    return np.maximum(0, z)

def leaky_relu(z, alpha=0.01):
    return np.where(z > 0, z, alpha * z)

def softmax(z):
    exp_z = np.exp(z - np.max(z, axis=0, keepdims=True))  # for numerical stability
    return exp_z / np.sum(exp_z, axis=0, keepdims=True)

# ========== PART 1: LINE GRAPH ACTIVATIONS ==========

z = np.linspace(-10, 10, 400)
sig = sigmoid(z)
th = tanh(z)
re = relu(z)
leaky = leaky_relu(z)

plt.figure(figsize=(12, 8))

# Sigmoid
plt.subplot(2, 2, 1)
plt.plot(z, sig, color='blue')
plt.title("Sigmoid")
plt.grid(True)
plt.axhline(0, color='gray', linestyle='--', linewidth=0.5)
plt.axvline(0, color='gray', linestyle='--', linewidth=0.5)

# Tanh
plt.subplot(2, 2, 2)
plt.plot(z, th, color='green')
plt.title("Tanh")
plt.grid(True)
plt.axhline(0, color='gray', linestyle='--', linewidth=0.5)
plt.axvline(0, color='gray', linestyle='--', linewidth=0.5)

# ReLU
plt.subplot(2, 2, 3)
plt.plot(z, re, color='red')
plt.title("ReLU")
plt.grid(True)
plt.axhline(0, color='gray', linestyle='--', linewidth=0.5)
plt.axvline(0, color='gray', linestyle='--', linewidth=0.5)

# Leaky ReLU
plt.subplot(2, 2, 4)
plt.plot(z, leaky, color='purple')
plt.title("Leaky ReLU")
plt.grid(True)
plt.axhline(0, color='gray', linestyle='--', linewidth=0.5)
plt.axvline(0, color='gray', linestyle='--', linewidth=0.5)

plt.tight_layout()
plt.show()

# ========== PART 2: SOFTMAX BAR GRAPH ==========

# Simulated input scores for 3 classes across 4 input sets
scores = np.array([
    [1.0, 2.0, 3.0, 4.0],
    [1.5, 1.0, 0.5, 2.0],
    [0.5, 0.5, 0.5, 0.5]
])

softmax_scores = softmax(scores)

# Plotting bar graphs for Softmax outputs
fig, axs = plt.subplots(1, 4, figsize=(14, 4))
class_labels = ['Class 1', 'Class 2', 'Class 3']

for i in range(4):
    axs[i].bar(class_labels, softmax_scores[:, i], color=['blue', 'green', 'orange'])
    axs[i].set_ylim(0, 1)
    axs[i].set_title(f'Softmax Output\nSet {i+1}')
    axs[i].set_ylabel("Probability")

plt.tight_layout()
plt.show()

# Optional: print values in terminal too
print("\nSoftmax Output for Each Input Set:")
for i in range(softmax_scores.shape[1]):
    print(f"Set {i+1}: {softmax_scores[:, i]}")
