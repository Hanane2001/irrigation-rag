
from app.modules.rag.chain import answer_question


question = "How can farmers improve irrigation water management?"

result = answer_question(question)

print("\nQUESTION:")
print(question)

print("\nGENERATED ANSWER:")
print(result["answer"])

print("\nSOURCES:")
for source in result["sources"]:
    print(
        f"- {source['source']} | "
        f"Page {source['page']}"
    )
