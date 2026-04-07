from langchain_groq import ChatGroq
import os

def get_llm():
    return ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

def planner_agent(state):
    question = state["question"]
    return {"plan": f"Search and analyze documents for: {question}"}

def retriever_agent(state):
    retriever = state["retriever"]
    docs = retriever.invoke(state["question"])
    return {"documents": docs}

def analyzer_agent(state):
    docs = state["documents"]
    content = "\n\n".join([doc.page_content for doc in docs])
    return {"analysis": content}

def summarizer_agent(state):
    llm = get_llm()   # ✅ create AFTER env loaded

    prompt = f"""
    Answer the question based on the analysis below:

    {state['analysis']}

    Question: {state['question']}
    """

    response = llm.invoke(prompt)

    return {"answer": response.content}