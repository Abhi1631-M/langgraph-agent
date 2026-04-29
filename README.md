
# Self-Correcting Research Agent 🔄

An AI research agent that automatically retries searches when 
results are low quality — built with LangGraph.

## How It Works

```
START → search web → evaluate quality
                          ↓          ↓
                       score ≥ 7   score < 7
                          ↓          ↓
                     format answer  retry search
                          ↓
                         END
```

## What Makes It Different

A normal agent searches once and gives whatever answer it gets.
This agent evaluates the quality of search results and 
automatically retries with the same query if the results 
aren't good enough — up to 3 attempts.

## Features
- Automatic quality evaluation of search results
- Self-correcting retry loop (max 3 attempts)
- Shows number of attempts taken for each answer
- Built on LangGraph state machine architecture

## Setup

1. Clone the repo
   ```bash
   git clone https://github.com/Abhi1631-M/langgraph-agent.git
   cd langgraph-agent
   ```

2. Create virtual environment
   ```bash
   python -m venv venv --without-pip
   venv\Scripts\activate
   python -m ensurepip --upgrade
   ```

3. Install dependencies
   ```bash
   python -m pip install -r requirements.txt
   ```

4. Create `.env` file
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. Run
   ```bash
   python agent.py
   ```

## Example Output

```
You: what is the population of Manipur in 2024?
Answer: The population of Manipur in 2024 is approximately 37 lakhs.
Attempts: 2   ← searched twice because first result was low quality
```

## Tech Stack
- Python 3.12
- LangGraph — stateful graph execution
- LangChain — LLM integration
- Groq API — Llama 3.3 70B
- DuckDuckGo Search — free real-time web search

## Key Concepts Used
- StateGraph — defines the graph structure
- TypedDict — typed state shared across all nodes
- Conditional edges — routing based on quality score
- Self-correction loop — retry until quality threshold met

## What I Learned
- How LangGraph differs from LangChain agents
- How to build stateful graphs with nodes and edges
- How conditional edges enable looping and branching
- Why LangGraph is needed for production AI agents
```

