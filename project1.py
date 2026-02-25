import numpy as np

def tanh(x):
    return np.tanh(x)

w1 = np.random.uniform(-0.5, 0.5, 2)   
w2 = np.random.uniform(-0.5, 0.5, 2)   

b1 = 0.5
b2 = 0.7

x = np.array([1.0, 2.0])

net1 = np.dot(w1, x) + b1
net2 = np.dot(w2, x) + b2


out1 = tanh(net1)
out2 = tanh(net2)

print("Weights for neuron 1:", w1)
print("Weights for neuron 2:", w2)
print("Output neuron 1:", out1)
print("Output neuron 2:", out2)