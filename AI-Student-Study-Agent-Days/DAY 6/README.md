# AI Student Study Agent – Workflows and LangGraph Study Assistant with Tools

**Notebook:** `day_6.ipynb`
**Project:** AI Student Study Agent

## What this notebook does
Build a LangGraph chatbot where the model can answer directly or call a Wikipedia search tool for additional study context.

## Concepts covered
- LangGraph state and message reducer
- Chatbot and tool nodes
- Conditional edges
- Binding tools to a model
- Streaming graph events

## Notebook flow
1. Install LangGraph and Wikipedia packages
2. Create a Wikipedia tool
3. Define graph state
4. Build chatbot and tool nodes
5. Compile and test the graph

## Requirements
- Python 3 / Google Colab
- Groq API key saved privately as `GROQ_API_KEY` (Colab Secrets or local `.env`)
- Install the packages shown in the first notebook cell

## How to run
1. Open the notebook in Google Colab or Jupyter.
2. Add your Groq API key securely; never paste it into a public notebook.
3. Run cells from top to bottom.
4. Try the example prompts and inspect the output.

This graph has no persistent checkpointer; each separate stream call starts a fresh conversation. The Wikipedia tool needs an internet connection.