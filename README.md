# 🤖  Free Chatbot (Gemini Powered)

A lightweight, conversational AI assistant built using **Streamlit** and powered by Google's **Gemini 2.5 Flash** model. This application provides a clean interface for chatting with the AI and maintains conversation history within the session.

## Features

* **Fast Response:** Utilizes the `gemini-2.5-flash` model for quick inference.
* **Context Awareness:** Stores message history in the session state so the AI remembers previous turns of the conversation.
* **Simple UI:** Clean, chat-style interface powered by Streamlit.
* **Secure Configuration:** Uses Streamlit secrets to safely handle API keys.

## Prerequisites

Before running the application, ensure you have the following:

* **Python:** Version 3.9 or higher is recommended.
* **Google API Key:** You need an API key from Google AI Studio. Get one [here](https://aistudio.google.com/app/apikey).

## Installation

1.  **Clone the repository** (if applicable) or download the source files.

2.  **Install Dependencies:**
    Install the required Python packages listed in `requirements.txt` (including Streamlit and the Google Generative AI SDK).

    ```bash
    pip install -r requirements.txt
    ```

## Configuration

To run this app, you must configure your Google API key using Streamlit's secrets management.

1.  Create a folder named `.streamlit` in the root directory of your project.
2.  Inside that folder, create a file named `secrets.toml`.
3.  Add your API key to the file in the following format:

    ```toml
    # .streamlit/secrets.toml
    GOOGLE_API_KEY = "AI..."
    ```

    > **Note:** The application specifically looks for `st.secrets["GOOGLE_API_KEY"]`.

## Project Structure

1. chatbot.py: The main application script containing the UI logic and Gemini API integration.

2. requirements.txt: A list of all Python dependencies required to run the project.

3. .streamlit/secrets.toml: (You must create this) Stores your sensitive API credentials.


## Usage

Once installed and configured, run the chatbot using the Streamlit CLI:

```bash
streamlit run chatbot.py


The application will open in your default web browser (usually at http://localhost:8501).



