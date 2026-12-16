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

# dot product 

multit multiplies coresponding pocesitionand add all the result 

the formula is 

```a · b = Σ(i=1 to n) aᵢ × bᵢ```

approach : compare of two Q and Doc_product

    q = [1.0, 2.0, 0.0] 
    dog_long = [10.0, 20.0, 0.0]

multiply coresponding value
     = (1 * 10 ) + (2 * 20) + (0.0 * 0.0)
     = (10) + (40) + (0.0)
     = 50
    
now we can commpare with q and doc_oter :

q = [1.0, 2.0, 0.0]
doc_other = [2.0, 1.0, 0.0]

multipy coresponding value 
      = (1.0 * 2.0) + (2.0 * 1.0) + (0.0 * 0.0)
      = (2) + (2) + (0)
      =4

# what we can understand is 

the long document  get a dot product of 50 while oter doc gets 4
higher dot product genunly indicate strong alignment

but the problem is :
the dot product efected by vectorsize.

## cosinesimilarity 
it help us to find the simularity of two vectors 

let's say i have queary 'i want to learn ML'
booke one has only introduction of ml not math any 0.90
book two has someother content .the precentail is 0.14

it suggest us book 1 because it has a bit of simularity.

the mathmetical formula :
```  Cosine Similarity = (a · b) / (||a|| × ||b||)```

calculate dot product :
     q.doc_product = 50

calculate lent of q 

  |q|=\sqrt{1^2+2^2+0^2}

  = sqrt(5) = 2.236

Calculate the length of doc_long
    
      |doc_long|=sqrt{10^2+20^2+0^2}
         = 100 + 400 + 0
         = sqrt(500) = 23.26

#divide
          cosine = 50 / 2.236 * 23.361 

          = 50 / 50 
          = 1 
this mean both vectore pointing to the same direction
even doc_long is 10x larger but sitill the same direction only.

## complete output 
```
doc_long  | euclid: 20.12 | dot: 50.0 | cosine: 500.0
doc_other | euclid: 1.41 | dot: 4.0 | cosine: 4.0
```