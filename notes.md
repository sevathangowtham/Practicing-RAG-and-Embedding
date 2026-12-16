embedding convert the text into list number or vector.similer meaning and nearby vetors.

RAG : retirive the chunk whose vectore are close to the question vector.

as we have seen inn the llm as well the same way to do them as well 

## how will it convert into on number?
will get to how internaly how it works and how it can be convert into one number too and so on. step by step.
```
q         = np.array([1.0, 2.0, 0.0])
doc_long  = np.array([10.0, 20.0, 0.0])
doc_other = np.array([2.0, 1.0, 0.0])
```
imagine we have three document one is the query which we are giving and second one is a document longer and discussing the same topic third is we have different topics .

# Euclidean Distance 
so whhat it do 
it calculate straight line distence betweentwo vector.

easy understanding is , what is the distence of both the vector . it will help us to calculate them. and it will tell how faraway aport those point those.

formula : Euclidean
```d(A,B) = √[ Σ(i=1 to n) (Aᵢ - Bᵢ)² ] ```
let's compare Q and Doc_long 
d(a,b) =[1.0, 2.0, 0.0] - [10.0, 20.0, 0.0]
    = [-9 , -18 ,0]
Sqr each number 
    = (-9)2  + (-18)2 + (0.0)2
    = 81 + 324 + 0
    = 405
    d = r(405) = 20.12
so the distance is approximately 20.12

# why Euclidean important

it will help us to calculate the actual different between two numarical