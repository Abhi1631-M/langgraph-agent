
import warnings
warnings.filterwarnings("ignore")
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from ddgs import DDGS   
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langgraph.graph import START

class ResearchState(TypedDict):
    question:str
    search_results:str
    quality_score:int
    attempts:int
    final_answer:str

load_dotenv(override=True)
llm=ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.environ.get("GROQ_API_KEY"),
    temperature=0
)

def search_node(state:ResearchState):
    question=state["question"]
    attempts=state["attempts"]

    with DDGS() as ddgs:
        results=list(ddgs.text(question, max_results=3))
        search_text="\n".join([r["title"]+": "+ r["body"]
                               for r in results])
        
    return{
             "search_results": search_text,
        "attempts": attempts + 1
    }

def evaluate_node(state:ResearchState):
    question=state["question"]
    search_results=state["search_results"]

    prompt = f"""
    Question:{question}
    Search Results: {search_results}
    
    Rate the quality of these search result from 1-10.
    Reply with ONLY a number between 1 and 10. 
    """
    response=llm.invoke(prompt)
    score =int(response.content.strip())

    return {"quality_score": score}

def format_node(state: ResearchState):
    question= state["question"]
    search_results=state["search_results"]

    prompt= f"""
    Based on these search results, answer the question clearly. 

    Question: {question}
    Search Results: {search_results}
    
    Give a clear, concise answer. 
    """

    response=llm.invoke(prompt)

    return {"final_answer":response.content.strip()}

def should_continue(state: ResearchState):
    if state["quality_score"]>=7:
        return "good"
    elif state["attempts"]>=3:
        return "good"
    else:
        return "retry"
    
graph=StateGraph(ResearchState)


graph.add_node("search", search_node)
graph.add_node("evaluate", evaluate_node)
graph.add_node("format",format_node)

graph.add_edge(START,"search")
graph.add_edge("search","evaluate")
graph.add_edge("format",END)

graph.add_conditional_edges(
        "evaluate",
        should_continue,
        {
            "good":"format",
            "retry":"search"
        }
    )
    
app=graph.compile()

def main():
    print("Self-Correcting Research Agent")
    print("-" * 40)

    while True:
        question=input("You: ").strip()

        if question.lower()=="exit":
            print("Goodbye!")
            break

        if not question:
            continue

        result=app.invoke({
            "question":question,
            "search_results":"",
            "quality_score":0,
            "attempts":0,
            "final_answer":""
        })

        print(f"\nAnswer: {result['final_answer']}")
        print(f"Attempts: {result['attempts']}")
        print("-" * 40)

if __name__ == "__main__":
    main()