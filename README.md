# Study Buddy

Study Buddy is a command-line tutoring tool that uses DeepSeek's hosted language model API through the OpenAI-compatible Python SDK. The program uses an AI tutor persona named Professor Vector to explain beginner-level machine learning concepts.

## Features

* Professor Vector uses a patient, encouraging, and beginner-friendly teaching style.
* The tutor explains machine learning concepts using simple examples.
* The tutor does not complete graded quizzes, tests, or exams for the student.
* The same question is tested using `temperature=0.2` and `temperature=0.9`.
* The program requests structured JSON output with exactly three fields:

  * `topic`
  * `explanation`
  * `follow_up_question`
* The JSON response is parsed and each field is printed separately.
* API and JSON errors are handled using `try/except` blocks.
* If invalid JSON is returned, the program retries one time.

## Project Structure

```text
study_buddy/
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── study_buddy_starter.py
└── README.md
```

### File Descriptions

* `.env` stores the real DeepSeek API key and should not be submitted or uploaded.
* `.env.example` shows the environment variable required to run the project.
* `.gitignore` prevents private and unnecessary files from being tracked by Git.
* `requirements.txt` lists the Python packages needed for the project.
* `study_buddy_starter.py` contains all of the Python code for the assignment.
* `README.md` explains the project and how to run it.

## Setup Instructions

### 1. Open the project folder

Open the `study_buddy` folder in Visual Studio Code.

### 2. Create a virtual environment

In the VS Code PowerShell terminal, run:

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

When the environment is active, the terminal should begin with:

```text
(.venv)
```

### 4. Install the required packages

```powershell
pip install -r requirements.txt
```

The project uses:

```text
openai
python-dotenv
```

### 5. Create the `.env` file

Create a file named `.env` in the project folder.

Add the following line:

```env
DEEPSEEK_API_KEY=your_actual_api_key_here
```

Replace `your_actual_api_key_here` with a valid DeepSeek API key.

Do not place quotation marks around the key.

### 6. Confirm `.env` is ignored

The `.gitignore` file should contain:

```text
.env
.venv/
__pycache__/
```

This prevents the private API key and virtual environment files from being uploaded or submitted.

### 7. Run the program

```powershell
python study_buddy_starter.py
```

The program will send the same machine learning question to the model using two different temperature settings. It will then request a structured JSON response and print each field separately.

## Temperature Comparison

The program uses the same question for both API requests:

```text
What is the difference between a vector and an embedding?
```

The first request uses:

```python
temperature=0.2
```

The second request uses:

```python
temperature=0.9
```

A lower temperature usually produces a more focused and consistent response. A higher temperature may produce more creative wording, examples, and variation.

## Structured JSON Output

The model is instructed to return valid JSON using exactly this structure:

```json
{
  "topic": "Main topic of the question",
  "explanation": "Beginner-friendly explanation",
  "follow_up_question": "A question that checks understanding"
}
```

The Python program parses the response using `json.loads()` and prints each value individually.

Example output:

```text
Topic: Embeddings

Explanation: An embedding is a learned vector that represents meaning and relationships.

Follow-up question: Why might similar words have nearby embedding values?
```

## Error Handling

The program includes error handling for:

* Missing or invalid API keys
* API connection failures
* Rate-limit errors
* General API errors
* Empty responses
* Invalid JSON responses

If the JSON cannot be parsed, the program prints:

```text
Invalid JSON, retrying...
```

It then makes one additional request before giving up.

## What I Learned

I noticed that the response with temperature 0.2 was more direct and stayed focused on answering the question. The response with temperature 0.9 included more details, examples, and a longer explanation. Even though both responses were helpful, I would use temperature 0.2 for a tutoring application because students should receive clear and consistent explanations when they are learning.

## Important Security Note

The `.env` file contains a private API key and should not be included in the project submission.

The `.env.example` file may be submitted because it only contains a placeholder:

```env
DEEPSEEK_API_KEY=your_key_here
```

