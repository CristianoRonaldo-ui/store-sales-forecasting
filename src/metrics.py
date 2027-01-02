import numpy as np


def rmsle(actual, predicted):
    """Return the root mean squared logarithmic error."""
    log_error = np.log1p(predicted) - np.log1p(actual)
    return np.sqrt(np.mean(log_error**2))
