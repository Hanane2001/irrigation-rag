
from app.modules.rag.retriever import search_documents


question = "How can farmers improve irrigation water management?"

results = search_documents(question)

print("Question:", question)
print("Retrieved documents:", len(results))

for index, doc in enumerate(results, start=1):
    print(f"\nResult {index}")
    print("Source:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:")
    print(doc.page_content[:300])
    print("-" * 60)
