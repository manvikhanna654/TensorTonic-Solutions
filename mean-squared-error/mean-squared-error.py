import numpy as np

def mean_squared_error(y_pred, y_true):
    """
    Returns: float MSE
    """
    # Convert inputs to NumPy arrays
    y_pred = np.array(y_pred)
    y_true = np.array(y_true)
    
    # Check if shapes match
    if y_pred.shape != y_true.shape:
        return None
    
    # Compute the mean of the squared differences
    mse = np.mean((y_pred - y_true)**2)
    
    return float(mse)