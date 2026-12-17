import numpy as np                                        # sorting scores
from sentence_transformers import SentenceTransformer, util   # embedding model + cosine helper
import anthropic                                       # official Claude client

model = SentenceTransformer("all-MiniLM-L6-v2")           # same embedding model for docs and query (golden rule)
client = anthropic.Anthropic()                # reads ANTHROPIC_API_KEY from your environment

docs = [                                                  # knowledge base, one chunk per line
    "Our refund policy allows returns within 30 days.",
    "Refunds are sent to your original payment method in 5 business days.",
    "Reset your password from the login page.",
    "Standard shipping takes 3 to 5 days.",
    "The cat sat on the sofa all afternoon.",
    "Contact support at help@example.com for any issue.",
]
doc_vecs = model.encode(docs)                             # INDEXING: embed all chunks once

def retrieve(query, k=3, min_score=0.3):                  # RETRIEVE step, wrapped as a function
    q_vec = model.encode(query)                           # embed the question
    scores = util.cos_sim(q_vec, doc_vecs)[0].numpy()     # cosine vs every chunk
    top_idx = np.argsort(scores)[::-1][:k]                # best k indices, highest first
    return [docs[i] for i in top_idx if scores[i] >= min_score]   # keep only chunks above the threshold (drops junk)

def answer(query):                                        # full RAG: retrieve -> augment -> generate
    chunks = retrieve(query)                              # R: get relevant chunks
    if not chunks:                                        # nothing relevant found
        return "I could not find this in the documents."  # honest fallback instead of guessing
    context = "\n".join(f"- {c}" for c in chunks)         # A: format chunks as a bullet list for the prompt
    prompt = (                                            # the augmented prompt
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say you don't know.\n\n"   # the rule that prevents hallucination
        f"Context:\n{context}\n\n"                        # retrieved text goes here
        f"Question: {query}"                              # the user's question
    )
    response = client.messages.create(                    # G: call the LLM
        model="claude-sonnet-4-6",                        # any Claude model works; check docs for the latest name
        max_tokens=300,                                   # cap the answer length
        messages=[{"role": "user", "content": prompt}],   # send our prompt as the user message
    )
    return response.content[0].text                       # the text of the model's reply

print(answer("how do I get my money back"))               # try it