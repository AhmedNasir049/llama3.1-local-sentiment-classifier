# Local Llama 3.1 Sentiment Classifier using LangChain

## Project Overview (Simple Explanation)

This project shows how to use a locally running Llama 3.1 Large Language Model (LLM) to classify product reviews.

The goal is very simple:

A user gives a product review.

Example:

"The phone battery is amazing and the performance is excellent."

The AI reads the review and decides whether the sentiment is:

- positive
- negative


## Why this project?

Large Language Models are powerful, but their answers can sometimes be inconsistent.

For example, the same question may produce:

- "The customer is happy"
- "The review is good"
- "Positive sentiment"

All these mean the same thing, but applications need a fixed output.

This project solves that problem by forcing the model to return only:

positive

or

negative


## How it works

The workflow is:

1. User provides a product review.

2. LangChain sends the review to the local Llama 3.1 model.

3. Llama 3.1 analyzes the text.

4. The output is checked.

5. The final result is returned in a fixed format.


## Technologies Used

### Llama 3.1

Llama 3.1 is the language model used for understanding the review.

The model runs locally, so no API key is required.


### Ollama

Ollama is used to run Llama 3.1 on your computer.

It provides a simple way to communicate with local LLM models.


### LangChain

LangChain connects the application with the LLM.

It manages:

- prompts
- model communication
- output handling


### Pydantic

Pydantic defines the expected output format.

It ensures the result is one of:

- positive
- negative


## Project Files

```
llama3.1_local_sentiment_classifier_project/

│
├── app.py
├── requirements.txt
└── README.md
```


## Installation

### Step 1: Install Ollama

Install Ollama from:

https://ollama.com


### Step 2: Download Llama 3.1

Run:

```
ollama pull llama3.1
```


Check the installed model:

```
ollama list
```


## Install Python Dependencies

Run:

```
pip install -r requirements.txt
```


## Run the Project

Execute:

```
python app.py
```


Example output:

```
sentiment='positive'
```


## How consistency is achieved

The project uses three methods:

### 1. Temperature = 0

The model is less random and gives more stable answers.


### 2. Fixed labels

The model is only allowed to return:

- positive
- negative


### 3. Output validation

The application checks the model response before accepting it.


## Example

Input:

```
The product stopped working after one day.
```

Output:

```
negative
```


Input:

```
The product quality is excellent and worth the money.
```

Output:

```
positive
```


## Future Improvements

This project can be extended with:

- more sentiment classes (neutral, mixed)
- batch review processing
- web API using FastAPI
- database storage
- evaluation metrics
- trust scoring for LLM outputs


## Purpose

This is a basic example of building a reliable AI application using:

Local LLM + LangChain + Structured Output Validation
