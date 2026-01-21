# News Retriever

This project was built while I was learning how large language models can work with external tools instead of answering only from static knowledge.

The goal is to retrieve **recent and relevant news articles** based on a user query and then reason over that information using an LLM. This makes the responses more grounded and useful compared to a normal chatbot.

---

## What this project does

- Accepts a topic or query from the user  
- Searches for relevant news articles from the web  
- Feeds the retrieved content to a language model  
- Generates a structured and meaningful response  

Instead of guessing, the model works with real news data.

---

## How it works (high level)

1. User provides a topic or question  
2. A retrieval step fetches related news articles  
3. The retrieved content is passed into an LLM  
4. The LLM reasons over the articles and produces an answer  

The project uses **LangGraph** to manage this flow, keeping retrieval and reasoning as separate steps.

---

## Tech stack

- Python  
- LangChain  
- LangGraph  
- Large Language Model (LLM)  
- Web/news search tool  

---

## Why I built this

I wanted to understand how **tool-using LLMs** work in practice, especially for tasks where up-to-date information matters.

This project helped me learn:
- How retrieval improves LLM reliability  
- How to structure multi-step reasoning using LangGraph  
- How to control the flow between tools and models  

---

## How to run (basic idea)

> This project assumes Python is already installed.

1. Clone the repository  
2. Install the required dependencies  
3. Configure API keys if needed  
4. Run the main script  
5. Enter a topic and get summarized news insights  

(Exact commands depend on your local setup and APIs used.)

---

## What I learned

- LLMs perform much better when grounded with real data  
- Separating retrieval and reasoning improves clarity  
- Graph-based workflows are easier to extend than linear chains  
- Tool selection directly affects response quality  

---

## Future improvements

- Add source citations for each response  
- Store retrieved articles in a vector database  
- Add a simple UI for querying  
- Improve ranking of retrieved news articles  

---

## Notes

This project is part of my learning path toward building **applied LLM systems**, especially retrieval-augmented and tool-based AI workflows.

---

## Resume-ready summary

Built a news retrieval system using LangGraph where an LLM retrieves, reasons over, and summarizes real-world news articles based on user queries.
