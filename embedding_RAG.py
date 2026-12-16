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

# embedding this will help us to find the closest words. 
# how closeness mesured. 
q          = np.array([1.0, 2.0, 0.0])              
doc_long   = np.array([10.0, 20.0, 0.0])          
doc_other  = np.array([2.0, 1.0, 0.0])

def euciled(a, b):
    return np.linalg.norm(a - b) #this will tell us how far away from the vector 

def dot(a, b):
    return np.dot(a, b)  # multiply with coresponding pocession

def cosine(a ,b):
    return np.dot(a, b) / np.linalg.norm(a) * np.linalg.norm(b)  # how my vectors are maching to queary.

for name, d in [("doc_long ", doc_long), ("doc_other", doc_other)]:   # loop over both candidate docs
    print(name,                                      # label which doc we are scoring
          "| euclid:", round(euciled(q, d), 2),       # distance: LOWER is closer
          "| dot:", round(dot(q, d), 2),             # dot: HIGHER is closer
          "| cosine:", round(cosine(q, d), 2))

