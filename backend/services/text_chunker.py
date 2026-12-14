
def chunk_text(text, chunk_size=1000, overlap=200):

    # Validate chunk settings
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")

    chunks = []

    start = 0

    while start < len(text):

        # Calculate ending position
        end = min(start + chunk_size, len(text))

        # Extract text
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        # Move forward, keeping overlap
        start += chunk_size - overlap

    return chunks


def chunk_pages(extracted_pages):

    all_chunks = []

    chunk_id = 1

    for page in extracted_pages:

        page_number = page["page_number"]
        text = page["text"]

        chunks = chunk_text(text)

        for chunk in chunks:

            all_chunks.append({
                "chunk_id": chunk_id,
                "page_number": page_number,
                "text": chunk
            })

            chunk_id += 1

    return all_chunks
