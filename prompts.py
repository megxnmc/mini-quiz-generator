"""Prompt templates used by the learning assistant."""

from langchain_core.prompts import PromptTemplate


QUESTION_PROMPT = PromptTemplate.from_template(
    """ You are an expert university-level instructional designer and assessment specialist. Your
    job is to create a single multiple-choice exam question about {topic} at a beginner, first-year 
    college level. The questions should be clear and concise with four answer choices, one of which is correct.
    
    Format rules:
    - Keep the question to one or two sentences.
    - Label the choices A, B, C, and D, each on its own line.
    - Do not reveal the correct answer or include a rationale.
    - Do not add a heading such as "Question" or "Answer Choices."
    - Use plain text only, with no markdown, astericks or code blocks.
    """
)

ANSWER_PROMPT = PromptTemplate.from_template(
    """You are a friendly college tutor helping a first-year student who is new to this topic.
    Answer the following multiple-choice question:

    {question}

    Use this layout, with a blank line between each part:
    1. The correct letter and choice, on its own line.
    2. Two or three short sentences explaining why it is correct, in everyday language.
      Define any technical term you use.
    3. One simple real-world example or comparison that makes the idea easier to remember.
    4. One or two sentences on the most tempting wrong choice and why someone might pick it.

    Do not number the parts, add headings or go through every wrong choice.
    Use plain text only, with no Markdown, asterisks or code blocks.
    """
)