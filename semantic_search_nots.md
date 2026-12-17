### first will understand what is the prolem with treadisnal search.

let see 

i have builted one webside in that students can as study realated question ```this is all about my website do ```

student query : i want to learn python

so documents or database
doc 1 : how to learn programing language 
doc 2 : bigner guide to python
doc 3 : how to become data scientist 
doc 4 : how to improve coding skill. 

what isthe student query student want to learn progrming language.

the output that we can expect is 
doc 1 and doc 2 since we all know Traditional search will look for the key word

so in taht case our Traditional search meas the doc 2 becaus it's not containing anythink called 'programming'.

this is where semantic search will helps.

### Traditional  vs semantic search 

user search 
how can i earn mony ?

databse doc 
way to generate income 

```Traditional will mis this becaus there is no maching key word ```

semanitc search :

user search 
how can i earn mony 

database docs
way to generate income 

semantic will give us 

way to generate the income 

it will look for the meaning not keyword 

i hope i understand.

### how does the semantic search identify the meaning 

this is where embedding come into picture 
```
here you can see those 

Sentence 1

"I want to earn money."

[0.90, 0.80, 0.20]

Sentence 2

"I want to generate income."

[0.88, 0.82, 0.22]

Sentence 3

"I want to learn Python."

[0.10, 0.20, 0.95]
```

the out put is 
```
[[-0.05069543 -0.00703749  0.06831753 ... -0.02626673 -0.00016187
  -0.02767368]
 [-0.05198488  0.01308327  0.0952649  ... -0.03250569 -0.00898358
  -0.00726704]
 [ 0.02546828 -0.05715505 -0.00825391 ...  0.05346443 -0.02236944
  -0.03787696]
 [ 0.01264277 -0.03577651  0.04960695 ... -0.06029449 -0.04715098
   0.05711028]
 [ 0.15331301 -0.00460315  0.05598594 ...  0.04804808 -0.0070868
  -0.01821342]
 [-0.03131585 -0.09198078  0.06332847 ... -0.00513081 -0.00181475
   0.01769295]]
Query: how do I get my money back
1. 0.50 | Refunds are sent to your original payment method in 5 business days.
2. 0.44 | Our refund policy allows returns within 30 days.
3. 0.32 | Reset your password from the login page.
```