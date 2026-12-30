# Agentic AI Learning

A hands-on learning repository exploring LLM APIs, prompt engineering techniques, and tokenization using Python.

## Topics Covered

- **LLM API basics** – Calling a chat completions endpoint through the OpenAI Python SDK pointed at Sarvam AI (`https://api.sarvam.ai/v2`).
- **Environment configuration** – Loading API keys securely from a local `.env` file with `python-dotenv`.
- **Prompt engineering**
  - **Zero-shot prompting** – Instructing the model with only a system prompt and no examples.
  - **Few-shot prompting** – Providing examples inside the system prompt to guide the model's behavior.
- **Tokenization** – Encoding text into token IDs and decoding them back using `tiktoken`.

## Repository Structure

```
.
├── hello_world/
│   ├── main.py          # First API call: sends "Hey There" and prints the response
│   └── .env             # Local API key (git-ignored)
├── prompts/
│   ├── zero.py          # Zero-shot prompting example (MathBoy persona)
│   ├── few.py           # Few-shot prompting example with Q&A examples
│   └── .env             # Local API key (git-ignored)
├── tokenization/
│   └── main.py          # Tokenize/decoding example with tiktoken
├── requirements.txt     # Python dependencies
└── README.md
```

## Prerequisites

- Python 3.10+
- A Sarvam AI API key

## Setup

1. **Create and activate a virtual environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys**

   Create a `.env` file inside the folder of the script you want to run (e.g. `hello_world/.env` or `prompts/.env`):

   ```env
   OPENAI_API_KEY=your_sarvam_api_key_here
   ```

   The scripts load this variable with `load_dotenv()`, and the OpenAI SDK automatically reads `OPENAI_API_KEY` from the environment. No shell export is needed.

   > `.env` files are listed in `.gitignore` and will not be committed. Never commit real API keys.

## Usage

Run scripts from the repository root with the virtual environment activated:

```bash
# Basic API call
python hello_world/main.py

# Zero-shot prompting
python prompts/zero.py

# Few-shot prompting
python prompts/few.py

# Tokenization (no API key required)
python tokenization/main.py
```

## Examples Explained

### `hello_world/main.py`
Minimal example that creates an `OpenAI` client with Sarvam's base URL and sends a single user message to the `deepseekv4.1-flash-1214` model.

### `prompts/zero.py` – Zero-Shot Prompting
Defines a system prompt that restricts the model to math questions and gives it the persona "MathBoy", without showing any example interactions. The user then asks a non-math question ("tell me a joke") to see the instruction followed.

### `prompts/few.py` – Few-Shot Prompting
Same task as `zero.py`, but the system prompt includes example Q&A pairs so the model can imitate the desired format and behavior.

### `tokenization/main.py` – Tokenization
Uses `tiktoken.encoding_for_model("gpt-4o")` to encode a sample sentence into token IDs and decode those IDs back into the original text.

```python
enc = tiktoken.encoding_for_model("gpt-4o")
tokens = enc.encode("Hey There! My name is Sagar.")
decoded = enc.decode(tokens)
```

## Notes

- Chat Completions is stateless: each request only knows the messages you send in that call. Conversation memory must be managed in your own `messages` list.
- Caching and inference are handled by the provider at the configured `base_url` (Sarvam AI), not by OpenAI. The OpenAI SDK is only the client.
- The API key is named `OPENAI_API_KEY` because the OpenAI SDK reads that variable by default, even when talking to a different compatible provider.
