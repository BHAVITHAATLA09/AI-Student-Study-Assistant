# AI Student Study Agent – First LLM Call with Groq

**Notebook:** `day_1.ipynb`
**Project:** AI Student Study Agent

## What this notebook does
Connect to a language model and define StudyMate AI behaviour with a system prompt.

## Concepts covered
- Calling an LLM with the OpenAI-compatible Groq SDK
- System and user messages
- Safe API-key handling
- Prompt design

## Notebook flow
1. Install the SDK
2. Load the key
3. Create the client
4. Define the StudyMate system prompt
5. Send a first study question

## Requirements
- Python 3 / Google Colab
- Groq API key saved privately as `GROQ_API_KEY` (Colab Secrets or local `.env`)
- Install the packages shown in the first notebook cell

## How to run
1. Open the notebook in Google Colab or Jupyter.
2. Add your Groq API key securely; never paste it into a public notebook.
3. Run cells from top to bottom.
4. Try the example prompts and inspect the output.

The model name may change over time. If Groq reports that the model is unavailable, choose a currently supported chat model in your Groq console.