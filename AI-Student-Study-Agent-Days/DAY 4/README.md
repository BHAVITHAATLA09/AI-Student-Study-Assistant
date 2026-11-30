# AI Student Study Agent – Tool-Calling Study Planner Agent

**Notebook:** `day_4.ipynb`
**Project:** AI Student Study Agent

## What this notebook does
Create an agent that can call Python tools to build a study plan, generate quiz questions, and record completed topics.

## Concepts covered
- Tool definitions with clear docstrings
- Pydantic input validation
- Agent creation with tools
- Tool results and agent trace
- Student progress data

## Notebook flow
1. Install LangChain agent packages
2. Define validated study tools
3. Create StudyMate agent
4. Ask it to plan a study day
5. Ask it to record a completed topic

## Requirements
- Python 3 / Google Colab
- Groq API key saved privately as `GROQ_API_KEY` (Colab Secrets or local `.env`)
- Install the packages shown in the first notebook cell

## How to run
1. Open the notebook in Google Colab or Jupyter.
2. Add your Groq API key securely; never paste it into a public notebook.
3. Run cells from top to bottom.
4. Try the example prompts and inspect the output.

