# AI Student Study Agent – Prompt Templates, Chains, Memory and Testing

**Notebook:** `day_3.ipynb`
**Project:** AI Student Study Agent

## What this notebook does
Use LangChain prompt templates and an LCEL chain for StudyMate, then run simple keyword-based checks.

## Concepts covered
- ChatPromptTemplate and MessagesPlaceholder
- LCEL prompt-model-parser chain
- Conversation history
- CSV-based prompt tests

## Notebook flow
1. Install LangChain packages
2. Connect ChatGroq
3. Build a study assistant prompt
4. Create a chain and ask helper
5. Run sample tests

## Requirements
- Python 3 / Google Colab
- Groq API key saved privately as `GROQ_API_KEY` (Colab Secrets or local `.env`)
- Install the packages shown in the first notebook cell

## How to run
1. Open the notebook in Google Colab or Jupyter.
2. Add your Groq API key securely; never paste it into a public notebook.
3. Run cells from top to bottom.
4. Try the example prompts and inspect the output.

Keyword checks are simple demonstrations, not a full evaluation of answer quality. Results can vary between model runs.