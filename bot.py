# WhatsApp Desktop Auto-Reply Bot (Windows/macOS)
# Uses pyautogui + pygetwindow to bring WhatsApp Desktop to the foreground,
# copies the current chat, sends it to Gemini via ask_gemini(), and pastes
# a short roast-style reply back into the chat input.
#
# Use responsibly and ethically. Test in your own chats.
import time
import hashlib
import sys

import pyautogui
import pyperclip
try:
    import pygetwindow as gw
except Exception as e:
    gw = None

from gemeni import ask_gemini

# Safety: leave failsafe enabled (move mouse to a corner to stop)
pyautogui.FAILSAFE = True

POLL_SECONDS = 5
last_hash = ""

def focus_whatsapp() -> bool:
    """Bring a WhatsApp window to the foreground if possible."""
    if gw is None:
        print("pygetwindow not installed. Run: pip install pygetwindow")
        return False
    # Try common titles
    titles = ["WhatsApp", "WhatsApp Desktop"]
    for t in titles:
        wins = [w for w in gw.getWindowsWithTitle(t) if w.visible]
        if wins:
            try:
                wins[0].activate()
                time.sleep(1)
                return True
            except Exception:
                try:
                    wins[0].restore()
                    wins[0].activate()
                    time.sleep(1)
                    return True
                except Exception:
                    pass
    return False

def copy_chat_text() -> str:
    """Select all text in the conversation and return it."""
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.3)
    pyautogui.hotkey("ctrl", "c")
    time.sleep(0.5)
    return pyperclip.paste().strip()

def send_reply(text: str) -> None:
    """Paste reply into chat input and press Enter."""
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.2)
    pyautogui.press("enter")

def main():
    if not focus_whatsapp():
        print("WhatsApp window not found. Open WhatsApp Desktop and bring a chat into view.")
        sys.exit(1)

    print("WhatsApp focused. Starting auto-reply loop...")
    global last_hash

    while True:
        time.sleep(POLL_SECONDS)

        chat = copy_chat_text()
        if not chat:
            continue

        state = hashlib.md5(chat.encode()).hexdigest()
        if state == last_hash:
            continue
        last_hash = state

        print("\n=== Copied Chat ===\n", chat)
        prompt = (
            "You are Naruto who roasts people in Hinglish (Hindi + English). "
            "Respond to the chat below in 1-2 short, witty lines. Keep it playful, not offensive.\n\n"
            f"{chat}"
        )
        reply = ask_gemini(prompt) or "koi reply nahi aaya"
        print("\n=== AI Reply ===\n", reply)

        try:
            send_reply(reply)
        except Exception as e:
            print("Could not paste/send reply:", e)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
