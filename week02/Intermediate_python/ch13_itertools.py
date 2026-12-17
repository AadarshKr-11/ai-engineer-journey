from itertools import batched, chain, islice, product, groupby
import time

# 1. batched: split into groups.
chunks = [f"chunk_{i}" for i in range(10)]
for batch in batched(chunks,4):
    print(batch)

# 2. chain: loop over several lists as one.
fda_results = ["label_1", "label_2"]
rag_results = ["passage_1", "passage_2", "passage_3"]

for content in chain(fda_results, rag_results):
    print(content)

# 3. islice: take the first N from a generator.

def fake_llm_stream(text):
    words = text.split()
    for word in words:
        time.sleep(0.2)
        yield word

answer = (
    "Metformin is a medicine used to treat type 2 diabetes. "
    "It lowers blood sugar by reducing the amount of glucose the liver releases "
    "and by helping the body respond better to insulin. "
    "Common side effects include nausea, diarrhoea and stomach upset, "
    "which often improve after the first few weeks. "
    "Always follow your doctor's advice and read the label before use."
)

for word in islice(fake_llm_stream(answer),10):
    print(word, end=" ", flush=True)
print()

# 4. product: every combination.
models = ["gpt-6-luna", "gpt-6.1-terra"]
efforts = ["none", "low", "medium"]

prod = product(models,efforts)
print(list(prod))

# 5. groupby: group consecutive items.
rows = [("Xelora", 1527.1), ("Aspirin", 12.5), ("Xelora", 1310.4), ("Aspirin", 9.8)]

grouped = groupby(rows, key=lambda x: x[0])
for key, value in grouped:
    print(key, list(value))

rows.sort()    
grouped = groupby(rows, key=lambda x: x[0])
for key, value in grouped:
    print(key, list(value))