# Prompt Router Application

## Project Overview

This project is a simple prompt routing application that uses a Large Language Model (LLM) to understand the intent of a user query and route it to the correct expert prompt. The system first classifies the user's message into one of several intents and then generates a response using a prompt designed for that specific intent.

The intents supported in this project are:

* code
* data
* writing
* career
* unclear

The application is implemented in Python and uses the Groq API to interact with an LLM model.

---

## How the System Works

The system follows these steps:

1. The user enters a message in the terminal.
2. The classifier sends the message to the LLM to determine the intent.
3. The detected intent and confidence score are returned.
4. The router selects the appropriate prompt based on the intent.
5. The LLM generates a response using the selected prompt.
6. The interaction is stored in a log file called `route_log.jsonl`.

---

## Project Structure

```
gpp-prompt-router
│
├── main.py
├── classifier.py
├── router.py
├── prompts.py
│
├── route_log.jsonl
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
│
├── .env.example
├── README.md
└── .dockerignore
```

---

## Requirements

* Python 3.10 or higher
* Docker
* Docker Compose
* Groq API key

---

## Environment Variables

Create a `.env` file using `.env.example`.

Example:

```
GROQ_API_KEY=your_api_key_here
```

Do not commit your actual API key to the repository.

---

## Running the Application Without Docker

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Create the environment file:

```
cp .env.example .env
```

3. Add your Groq API key to `.env`.

4. Run the application:

```
python main.py
```

5. Enter a message in the terminal to test the system.

---

## Running the Application With Docker

1. Build the Docker image:

```
docker compose build
```

2. Run the application:

```
docker compose run prompt-router
```

3. Enter messages in the terminal to interact with the prompt router.

---

## Log File

The file `route_log.jsonl` stores logs of the user queries and detected intents during testing. Each line represents one interaction.

Example:

```
{"message":"how to sort elements","intent":"code","confidence":1.0}
{"message":"write a leave email","intent":"writing","confidence":0.92}
```

---

## Notes

This project demonstrates basic prompt routing using an LLM API. The goal is to show how user queries can be classified and handled with different expert prompts using a simple architecture.
