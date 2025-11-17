import numpy as np
from scipy.optimize import curve_fit


def fit_func (x, a, b):
    return a * x + b

def find_coefficients(x, y):
    popt, pcov = curve_fit(fit_func, x, y)
    print(popt)
    return popt
