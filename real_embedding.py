from sentence_transformers import SentenceTransformer, util   # SentenceTransformer = the model loader; util has ready-made cosine

model = SentenceTransformer("all-MiniLM-L6-v2")    # downloads and loads a small pretrained embedding mode

query = "i'm playing the game of cricket"               # what the user types; note it shares NO words with the refund sentence below

docs = [                                           # our tiny "knowledge base" of three chunks
    "Our refund policy allows returns within 30 days.",   # relevant by meaning, not by words
    "The cat sat on the sofa all afternoon.",             # irrelevant on purpose
    "Reset your password from the login page.",           # also irrelevant, but business-like text
]

q_vec = model.encode(query)                        # text -> one vector (a numpy array of 384 numbers)
d_vecs = model.encode(docs)                        # list of texts -> one vector per text (3 rows x 384 columns)

print("one vector shape:", q_vec.shape)            # confirms the dimension count: (384,)
print("first 5 numbers :", q_vec[:5].round(3))     # peek at the raw numbers; they look random because the meaning is spread across all 384

scores = util.cos_sim(q_vec, d_vecs)[0]            # cosine between the query and every doc; [0] takes the single row of results

for doc, s in zip(docs, scores):                   # pair each doc with its score
    print(round(float(s), 2), "|", doc)            # float() converts the tensor to a normal number, round() keeps it readable