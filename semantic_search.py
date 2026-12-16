# easy to keep in mind is : semantic The LLM prompt has limited space, and extra irrelevant text adds noise. RAG sends only the top-k best chunks (usually k = 3 to 5).
# But semantic search tries to understand the meaning and context of your query.
# it try to give exact one insted of giving so many 
#top-K means selecting the K highest-ranking results from a collection of search results.

import numpy as np                                        # used for sorting scores
from sentence_transformers import SentenceTransformer, util   # model loader + cosine helper

model = SentenceTransformer("all-MiniLM-L6-v2")           # same model for documents AND query (golden rule)

docs = [                                                  # our small knowledge base, one chunk per line
    "Our refund policy allows returns within 30 days.",
    "Refunds are sent to your original payment method in 5 business days.",
    "Reset your password from the login page.",
    "Standard shipping takes 3 to 5 days.",
    "The cat sat on the sofa all afternoon.",
    "Contact support at help@example.com for any issue.",
]

doc_vecs = model.encode(docs)                             # INDEXING: embed every chunk once (6 x 384); in real RAG this is stored in a vector DB
print(doc_vecs)

query = "how do I get my money back"                      # what the user asks
q_vec = model.encode(query)                               # QUERYING: embed the question live, with the same model

scores = util.cos_sim(q_vec, doc_vecs)[0].numpy()         # cosine vs every chunk; [0] = the single query row; .numpy() makes it a plain array

k = 3                                                     # how many chunks we want to keep
top_idx = np.argsort(scores)[::-1][:k]                    # argsort = indices from lowest to highest score; [::-1] flips to highest first; [:k] keeps the best k

print("Query:", query)                                    # show what we searched
for rank, i in enumerate(top_idx, start=1):               # loop over the winners, numbering from 1
    print(f"{rank}. {scores[i]:.2f} | {docs[i]}")         # rank, score (2 decimals), and the chunk text