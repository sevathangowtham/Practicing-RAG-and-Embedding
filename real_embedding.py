# RAG demo: embeddings + retrieval + prompt building (NO API key needed)
# Install once:  pip install sentence-transformers
# Run:           python rag_no_key.py

import numpy as np                                            # used to sort the similarity scores
from sentence_transformers import SentenceTransformer, util   # model loader + ready-made cosine similarity

# ---------- 1. LOAD THE EMBEDDING MODEL ----------
model = SentenceTransformer("all-MiniLM-L6-v2")               # small pretrained model (384 dims); downloads ~90 MB on first run; same model for docs AND queries

# ---------- 2. KNOWLEDGE BASE (our "documents") ----------
docs = [                                                      # one chunk of text per line
    "Our refund policy allows returns within 30 days.",
    "Refunds are sent to your original payment method in 5 business days.",
    "Reset your password from the login page.",
    "Standard shipping takes 3 to 5 days.",
    "The cat sat on the sofa all afternoon.",
    "Contact support at help@example.com for any issue.",
]

# ---------- 3. INDEXING (done once) ----------
doc_vecs = model.encode(docs)                                 # turn every chunk into a vector (6 rows x 384 columns); real RAG stores this in a vector DB

# ---------- 4. RETRIEVE ----------
def retrieve(query, k=3, min_score=0.3):                      # k = how many chunks to keep, min_score = junk filter
    q_vec = model.encode(query)                               # embed the user's question with the SAME model
    scores = util.cos_sim(q_vec, doc_vecs)[0].numpy()         # cosine similarity vs every chunk; [0] = the single query row; .numpy() = plain array
    top_idx = np.argsort(scores)[::-1][:k]                    # argsort gives low-to-high indices; [::-1] flips to high-to-low; [:k] keeps the best k
    results = []                                              # will hold (score, chunk) pairs
    for i in top_idx:                                         # loop over the best k indices
        if scores[i] >= min_score:                            # skip chunks that are too weak (they add noise)
            results.append((float(scores[i]), docs[i]))       # float() converts numpy number to normal number
    return results                                            # list of relevant chunks with their scores

# ---------- 5. AUGMENT (build the prompt) ----------
def build_prompt(query, chunks):                              # chunks = output of retrieve()
    context = "\n".join(f"- {text}" for _, text in chunks)    # turn chunks into a bullet list (ignore the score with _)
    return (                                                  # the prompt an LLM would receive
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say you don't know.\n\n"   # rule that prevents hallucination
        f"Context:\n{context}\n\n"                            # retrieved text goes here
        f"Question: {query}"                                  # the user's question
    )

# ---------- 6. RUN THE PIPELINE ----------
def ask(query):                                               # full RAG without the final LLM call
    chunks = retrieve(query)                                  # R: retrieve
    print("\nQuestion:", query)                               # show the question
    print("\nRetrieved chunks:")                              # show what retrieval found
    if not chunks:                                            # nothing passed the threshold
        print("  (none) -> the LLM would answer: 'I could not find this in the documents.'")
        return                                                # stop here, do not build a prompt
    for score, text in chunks:                                # print each chunk with its score
        print(f"  {score:.2f} | {text}")
    print("\nPrompt that would be sent to the LLM:\n")        # A: augment
    print(build_prompt(query, chunks))                        # print the final prompt

ask("can i get support email id ")                             # relevant question: should retrieve the 2 refund chunks
ask("who won the cricket match")                              # off-topic question: should retrieve nothing useful

# ---------- OPTIONAL: real LLM answer (needs API key) ----------
# pip install anthropic
# set ANTHROPIC_API_KEY=sk-ant-...     (Windows cmd, same terminal)
#
# import anthropic
# client = anthropic.Anthropic()
# reply = client.messages.create(
#     model="claude-sonnet-4-6", max_tokens=300,
#     messages=[{"role": "user", "content": build_prompt(query, chunks)}],
# )
# print(reply.content[0].text)