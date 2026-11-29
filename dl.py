import numpy as np

def step(x):
     return 1 if x>=0 else 0
def preceptron(x,w,b):
    def AND(x): return preceptron (x,np.array([1,1]),-1.5)
    def OR(x): return preceptron (x,np.array([1,1]),-0.5)
    def NAND(x): return preceptron (x,np.array([-1,-1]),1.5)
    def XOR(x):
         h1 = OR(x) # hidden neuron
         h2 = NAND(x)
         return AND(np.array([h1,h2])) # output neuron
print ("x1 x2 | XOR")
for x in [(0,0),(0,1),(1,0),(1,1)]:
     print (f"{x[0]} {x[1]} | {XOR(np.array(x))}")
