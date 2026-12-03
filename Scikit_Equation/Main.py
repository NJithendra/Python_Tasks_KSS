#Scikit-Learning-Equation

from random import randint
from sklearn.linear_model import LinearRegression
# Step 1: Create training dataset
TRAIN_SET_LIMIT = 1000
TRAIN_SET_COUNT = 100
TRAIN_INPUT = []
TRAIN_OUTPUT = []
# Step 2: Generate random inputs and outputs
for i in range(TRAIN_SET_COUNT):
    a = randint(0, TRAIN_SET_LIMIT)
    b = randint(0, TRAIN_SET_LIMIT)
    c = randint(0, TRAIN_SET_LIMIT)
    d = randint(0, TRAIN_SET_LIMIT)

    op = (7*a) + (3*b) + (4*c) + (9*d)
    TRAIN_INPUT.append([a, b, c, d])
    TRAIN_OUTPUT.append(op)
# Step 3: Train the Linear Regression model
predictor = LinearRegression()
predictor.fit(X=TRAIN_INPUT, y=TRAIN_OUTPUT)
# Step 4: Test the model
X_TEST = [[10, 20, 30, 40]]
outcome = predictor.predict(X=X_TEST)
coefficients = predictor.coef_
print("Outcome:", outcome)
print("Coefficients:", coefficients)
print("Intercept:", predictor.intercept_)
