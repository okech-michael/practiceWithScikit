# linear_regression_example.py
import numpy as np
from sklearn.linear_model import LinearRegression

def train_linear_model():
    """
    Demonstrate how to fit a simple linear regression model.

    This example uses a small dataset and prints coefficients.
    """
    X = np.array([[1], [2], [3], [4]])
    y = np.array([2, 4, 6, 8])
    model = LinearRegression()
    model.fit(X, y)
    print("Coefficient:", model.coef_)
    print("Intercept:", model.intercept_)

if __name__ == "__main__":
    train_linear_model()
