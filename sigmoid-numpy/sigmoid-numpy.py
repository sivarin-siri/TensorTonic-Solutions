import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    # Write code herezzzz
    x = np.array(x, dtype=float)
    return 1 / (1 + np.exp(-x))
    pass