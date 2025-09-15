# Auto reply AI Chat Bot (Gemini)

A small automation that watches your **WhatsApp Desktop** window, copies the current chat text,
sends it to **Google Gemini**, and pastes a short witty/roast-style reply back into the chat input.

> Use responsibly and ethically. Test in your own chats. Do not harass anyone.

## Project Structure

```
.
├── bot.py          # Main automation loop: focuses WhatsApp, reads chat, asks Gemini, pastes reply
├── gemeni.py       # Gemini helper with `ask_gemini(prompt)`
├── getcursor.py    # Utility to print mouse coordinates (useful for troubleshooting UI)
├── 1.py            # Tiny input demo script
└── requirements.txt
```

## Requirements

- Python 3.9+ (tested on 3.10/3.11)
- **WhatsApp Desktop** app (keep one chat open/selected)
- Permissions:
  - On macOS: grant **Accessibility** permissions to your terminal/IDE (System Settings → Privacy & Security → Accessibility).
  - On Windows: run the script in a normal desktop session (not Remote Desktop without UI access).
- A Google Gemini API key

### Python packages

See `requirements.txt`:
- `google-generativeai` – official Gemini SDK
- `pyautogui`, `pygetwindow`, `pyperclip` – UI automation + clipboard
- plus their lightweight dependencies (`Pillow`, `mouseinfo`, etc.)

Install all:
```bash
pip install -r requirements.txt
```

## Setup your Gemini API Key

1. Create an API key from Google AI Studio.
2. **Do not commit your real key to GitHub.** Use an environment variable.

On macOS/Linux (bash/zsh):
```bash
export GEMINI_API_KEY="(add your api key xxxxxxxxxxxxxxxxxxx)"
```

On Windows (PowerShell):
```powershell
setx GEMINI_API_KEY "(add your api key xxxxxxxxxxxxxxxxxxx)"
# restart your terminal to load it into the environment
```

You can also set a custom model:
```bash
export GEMINI_MODEL="gemini-1.5-flash"
```

## How to Run

1. Open **WhatsApp Desktop**, click into a chat (so the input box is focused).
2. In a terminal, from the project folder:

   ```bash
   python bot.py
   ```

   You should see:
   - "WhatsApp focused. Starting auto-reply loop..."
   - The bot will poll every 5 seconds, copy chat text, generate a reply, and paste it.

3. Stop with `Ctrl + C`.

### Troubleshooting

- If it says **"WhatsApp window not found"**, make sure the app title contains “WhatsApp” and the window is visible.
- If pasting lands in the wrong place, click the chat input once and run again.
- If you get **google-generativeai not installed**, run:
  ```bash
  pip install -r requirements.txt
  ```
- If you see **Missing GEMINI_API_KEY**, set the env var (see above).

## Customizing the Reply Persona

The prompt in `bot.py` is:
> "You are Naruto who roasts people in Hinglish ..."

Edit the `prompt` string in `bot.py` to change tone, persona, or language.
Keep replies **playful and respectful**.

## Security & Privacy

- The script reads your current chat text and sends it to Gemini. **Do not** use in confidential conversations.
- Keep your API key **outside** your repository. Use environment variables.

## GitHub Upload

1. Initialize git and create a repo:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: WhatsApp Roast Bot"
   ```
2. Create a new GitHub repo from the GitHub UI, then connect:
   ```bash
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git branch -M main
   git push -u origin main
   ```

## License

MIT. Create a `LICENSE` file if needed.
