"""
Builds the chains for QA and Summarization with strict prompts and citations.
"""
import os
from typing import List, Dict, Any
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.docstore.document import Document
from . import settings, prompts

def format_context(docs: List[Document]) -> str:
    lines = []
    for d in docs:
        src = d.metadata.get("source", "uploaded")
        part = d.metadata.get("part", None)
        cite = f"{src}" + (f":part{part}" if part is not None else "")
        lines.append(d.page_content.strip() + f"\n[Citation: {cite}]")
    return "\n\n---\n\n".join(lines)

def llm():
    return ChatGroq(
        groq_api_key=settings.GROQ_API_KEY,
        model=settings.LLM_MODEL_NAME,
        temperature=settings.LLM_TEMPERATURE,
        max_tokens=settings.LLM_MAX_TOKENS,
    )

def make_qa_chain():
    def _run(inputs):
        query = inputs["question"]
        docs = inputs["docs"]
        ctx = format_context(docs)
        prompt = prompts.QA_PROMPT.format(context=ctx, question=query)
        res = llm().invoke(prompt)
        return res.content if hasattr(res, "content") else str(res)
    return RunnableLambda(_run) | StrOutputParser()

def make_summarize_chain():
    def _run(inputs):
        docs = inputs["docs"]
        ctx = format_context(docs)
        prompt = prompts.SUMMARIZE_PROMPT.format(context=ctx)
        res = llm().invoke(prompt)
        return res.content if hasattr(res, "content") else str(res)
    return RunnableLambda(_run) | StrOutputParser()
