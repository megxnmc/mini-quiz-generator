# Mini Quiz Generator

A command-line Python app that uses Claude and LangChain to create a
multiple-choice question on any topic, then explain the answer.

## How it works

The app runs two steps in order:

1. The question chain takes a topic and writes a multiple-choice question.
2. The answer chain takes that question and explains the correct answer.

## Built with

- Python
- LangChain
- Claude API (Anthropic)

## Setup

1. Create and activate a virtual environment (Windows PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install the packages:

   ```powershell
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder with your API key:

   ```
   ANTHROPIC_API_KEY=your-key-here
   ```

## Usage

```powershell
python main.py
```

Enter a topic when asked, and the app prints a question and its answer.

## Example

```
Paste a real run of your program here
```

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Gets the topic and displays the quiz |
| `quiz_generator.py` | Runs the question and answer chains |
| `prompts.py` | Holds the prompt templates |
| `config.py` | Loads the API key and sets up Claude |

## Acknowledgements

Based on a Codecademy project, adapted to use Claude and LangChain's
newer pipe syntax.