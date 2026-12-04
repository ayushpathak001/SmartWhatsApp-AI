# SmartWhatsApp-AI

An intelligent, Python-based WhatsApp chatbot that monitors incoming messages via screen automation, generates context-aware responses using OpenAI / LLM APIs, and replies automatically in real time.

---

## Key Features

- **Automated Message Detection:** Continuously monitors your WhatsApp chat window to detect new incoming messages (e.g., via `us_last_mess` tracking) without triggering duplicate replies.
- **AI-Powered Responses:** Integrates with OpenAI / LLM APIs to generate natural, relevant, and intelligent replies based on chat context.
- **Zero-API UI Automation:** Uses screen and cursor automation (`PyAutoGUI` / `Pyperclip`) to read messages and send replies directly through the WhatsApp Web or Desktop interface.
- **Modular Architecture:** Cleanly separates UI automation utilities, LLM API handling, and the core execution loop for easy customization.

---

## Tech Stack & Prerequisites

- **Language:** Python 3.8+
- **Core Libraries:**
  - `openai` (LLM response generation)
  - `pyautogui` (mouse movement, clicking, and keyboard simulation)
  - `pyperclip` (clipboard management for reading and pasting text)
  - `python-dotenv` (environment variable management)
- **Prerequisites:**
  - A valid **OpenAI API Key** (or compatible LLM API key)
  - **WhatsApp Desktop** or **WhatsApp Web** logged in on your primary monitor

---

## Project Structure

```text
SmartWhatsApp-AI/
├── main.py            # Main entry point, automation loop, and message-checking logic (us_last_mess)
├── client.py          # OpenAI / LLM API client setup and response generation
├── program.py         # Screen automation helpers, cursor positioning, and clipboard utilities
├── .env               # Environment variables (API keys - ignored by Git)
├── .gitignore         # Specifies files and directories excluded from version control
├── .gitattributes     # Git path-specific attributes and line-ending configurations
└── README.md          # Project documentation
```

---

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com<your-username>/SmartWhatsApp-AI.git
cd SmartWhatsApp-AI
```

### 2. Create and Activate a Virtual Environment
**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install openai pyautogui pyperclip python-dotenv
```
*(If your repository includes a `requirements.txt` file, run `pip install -r requirements.txt` instead.)*

### 4. Configure Environment Variables
Create a `.env` file in the root directory of the project and add your API key:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

---

## Usage Instructions

1. **Open WhatsApp:** Launch **WhatsApp Desktop** or open **WhatsApp Web** in your browser and ensure it is visible on your screen.
2. **Calibrate Screen Coordinates (if required):** Because screen resolutions and window layouts vary, run `program.py` (or inspect its coordinate values) to verify that the cursor click and drag coordinates match your WhatsApp chat area and message input box.
3. **Start the Bot:**
   ```bash
   python main.py
   ```
4. **Select a Chat:** Open the target conversation in WhatsApp. The script will automatically detect new incoming messages, pass them to `client.py`, and send the AI-generated reply.
5. **Stop the Bot:** Move your mouse cursor rapidly to any corner of the screen (PyAutoGUI failsafe) or press `Ctrl + C` in the terminal.

---

## Disclaimer

This project is intended strictly for **educational and personal experimentation purposes**. Automating user actions on WhatsApp via UI/screen scripts may violate WhatsApp's Terms of Service and could result in temporary or permanent account restrictions. Use responsibly and at your own risk.
