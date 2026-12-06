# App Reviews Analyzer with Local LLM (Alura Challenge)

Final challenge project for the **Applied AI in Python** course on **Alura**. The repository processes multilingual app reviews using Python and the **OpenAI SDK** connected to a local language model.

## Project Structure

* **`Desafio_resenhas-app-gpt.py`**: Main challenge script that loads, translates, classifies, and summarizes user reviews.
* **`chamada-ao-llm.py`**: Initial script validating the connection between the `OpenAI` client and the local LLM server.
* **`resenhas-app-gpt.txt`**: Input dataset containing raw user reviews formatted as `id$user$review`.

## How `Desafio_resenhas-app-gpt.py` Works

1. **File Loading**: Reads `resenhas-app-gpt.txt` line by line into a Python list.
2. **Local LLM Extraction (`OpenAI` Client)**: Sends the reviews to the local **`google_gemma-3-1b-it`** model running via **LM Studio** (`http://localhost:1235/v1`) to extract structured JSON containing `id`, `usuario`, `resenhaOriginal`, `resenhaPt` (Portuguese translation), and `avaliacao` (`POSITIVA`, `NEGATIVA`, or `NEUTRA`).
3. **JSON Parsing**: Converts the model's JSON response into a Python `list[dict]`.
4. **Categorization & Serialization**: Counts positive, neutral, and negative reviews using `match`/`case` and joins all items into a single formatted string.

## How to Run

1. Start **LM Studio**, load **`google_gemma-3-1b-it`**, and enable the local server on port `1235`.
2. Set up the virtual environment and install the dependency:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install openai
