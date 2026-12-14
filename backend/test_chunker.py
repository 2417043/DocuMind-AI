from services.text_chunker import chunk_text

text = "A" * 2500

chunks = chunk_text(text, chunk_size=1000, overlap=200)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"Chunk {i}: {len(chunk)} characters")
    