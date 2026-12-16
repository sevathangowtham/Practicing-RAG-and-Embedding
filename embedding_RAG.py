import numpy as np                                  # numpy does fast vector math; the only dependency

cat  = np.array([0.90, 0.90, 0.00]) # mostly animal, very domestic, not a machine
dog  = np.array([0.90, 0.95, 0.00]) # almost the same as cat
lion = np.array([0.95, 0.10, 0.00]) # animal, but not domestic
car  = np.array([0.00, 0.10, 0.95])  

def colsecoin(a,b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
print('cat vs dog', round(colsecoin(cat , dog),2))
print('cat vs lion', round(colsecoin(cat , dog),2))
print("cat vs car :", round(colsecoin(cat, car), 2))