
from services.llm_service import generate_answer


def summarize_document(extracted_pages):

    # Store intermediate summaries
    chunk_summaries = []

    # Process 5 pages at a time
    pages_per_chunk = 5

    for start in range(0, len(extracted_pages), pages_per_chunk):

        page_group = extracted_pages[
            start:start + pages_per_chunk
        ]

        # Combine text from these pages
        document_text = ""

        for page in page_group:
            document_text += (
                f"\n[Page {page['page_number']}]\n"
                f"{page['text']}\n"
            )

        question = """
        Summarize the following document section.

        Include:
        1. Main topic
        2. Important points
        3. Key findings

        Use simple and clear English.
        Preserve page references.
        """

        summary = generate_answer(
            question=question,
            context=document_text
        )

        chunk_summaries.append(summary)

    # Combine all intermediate summaries
    combined_context = "\n\n".join(chunk_summaries)

    # Generate final summary
    final_summary = generate_answer(
        question="""
        Create a final document summary using these section summaries.

        Include:
        1. Overall overview
        2. Main topics
        3. Important key points
        4. Major findings
        5. Conclusion

        Avoid repetition and preserve page references.
        """,
        context=combined_context
    )

    return final_summary
