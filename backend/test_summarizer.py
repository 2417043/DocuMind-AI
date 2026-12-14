
from services.summarizer import summarize_document

# Sample document pages
extracted_pages = [
    {
        "page_number": 1,
        "text": """
        Artificial Intelligence (AI) is a branch of
        computer science that enables machines to
        perform tasks that normally require human
        intelligence.
        """
    },
    {
        "page_number": 2,
        "text": """
        Machine Learning is a subset of AI.
        It allows computers to learn patterns from data
        and make predictions without being explicitly
        programmed for every task.
        """
    },
    {
        "page_number": 3,
        "text": """
        Deep Learning is a subset of Machine Learning.
        It uses artificial neural networks to process
        complex information such as images, audio,
        and natural language.
        """
    }
]

# Generate document summary
summary = summarize_document(extracted_pages)

print("\n========== DOCUMENT SUMMARY ==========")
print(summary)
print("\n=======================================")
