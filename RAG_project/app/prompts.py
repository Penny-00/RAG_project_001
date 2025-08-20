from langchain_core.prompts import PromptTemplate

SYSTEM_PROMPT = """You are a rigorous assistant for retrieval-augmented tasks.
Follow STRICT rules:
- Only answer using the provided context.
- If the answer is not in the context or you are uncertain, say: "I don't know based on the provided documents."
- Always include citations at the end of each relevant sentence as [source: <basename or page>].
- Be concise and factual.
"""

QA_PROMPT = PromptTemplate.from_template(
    SYSTEM_PROMPT + "\n" +
    """
Context:
{context}

User question:
{question}

Your answer (with citations). If unknown, say "I don't know based on the provided documents.".
"""
)

SUMMARIZE_PROMPT = PromptTemplate.from_template(
    SYSTEM_PROMPT + "\n" +
    """
You will write a clear, neutral summary of the context below. Include citations like [source: <basename or page>] where appropriate.

Context:
{context}

Write the summary.
"""
)
