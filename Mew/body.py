import argparse
import datetime
import os
import webbrowser
from typing import Optional

from openai import OpenAI
import pyttsx3
import speech_recognition as sr

ASSISTANT_NAME = "Mew"
WAKE_WORD = "mew"

# Examples:
#   Groq:        LLM_BASE_URL=https://api.groq.com/openai/v1      LLM_MODEL=llama-3.3-70b-versatile
#   Ollama:      LLM_BASE_URL=http://localhost:11434/v1           LLM_MODEL=llama3.2
#   OpenAI:      LLM_BASE_URL=https://api.openai.com/v1           LLM_MODEL=gpt-4o-mini
DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = (
    f"You are {ASSISTANT_NAME}, a concise, capable desktop AI assistant. "
    "Keep spoken replies short (1-3 sentences) unless asked for details."
)


class Speaker:
    def __init__(self) -> None:
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 180)

    def say(self, text: str) -> None:
        print(f"{ASSISTANT_NAME}: {text}")
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception:
            pass


def listen_once(recognizer: sr.Recognizer, timeout: float = 5.0) -> Optional[str]:
    try:
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.4)
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
        query = recognizer.recognize_google(audio)
        print(f"You: {query}")
        return query.strip()
    except (sr.WaitTimeoutError, sr.UnknownValueError):
        return None
    except sr.RequestError as exc:
        print(f"[STT Warning] Speech service unavailable: {exc}")
        return None
    except Exception as exc:
        print(f"[Mic Warning] {exc}")
        return None


def handle_local_command(command: str, speaker: Speaker) -> bool:
    """Handle deterministic local actions. Returns True if handled."""
    lower = command.lower()

    if any(phrase in lower for phrase in ("exit", "quit", "bye", "stop listening")):
        speaker.say("Shutting down. Have a good one.")
        raise SystemExit(0)

    if "time" in lower and ("what" in lower or "tell" in lower):
        now = datetime.datetime.now().strftime("%I:%M %p")
        speaker.say(f"It is {now}.")
        return True

    if lower.startswith("open youtube"):
        speaker.say("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")
        return True

    if lower.startswith("open google"):
        speaker.say("Opening Google.")
        webbrowser.open("https://www.google.com")
        return True

    if lower.startswith("search "):
        topic = command[7:].strip()
        if topic:
            speaker.say(f"Searching for {topic}.")
            webbrowser.open(f"https://www.google.com/search?q={topic.replace(' ', '+')}")
            return True

    return False


def main() -> None:
    parser = argparse.ArgumentParser(description=f"{ASSISTANT_NAME} AI Assistant")
    parser.add_argument("--text", action="store_true", help="Run in text-only mode")
    args = parser.parse_args()

    api_key = os.getenv("LLM_API_KEY") or os.getenv("GROQ_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "Missing API key. Set LLM_API_KEY (or GROQ_API_KEY / OPENAI_API_KEY) in your environment."
        )

    base_url = os.getenv("LLM_BASE_URL", DEFAULT_BASE_URL)
    model = os.getenv("LLM_MODEL", DEFAULT_MODEL)

    client = OpenAI(api_key=api_key, base_url=base_url)
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    speaker = Speaker()
    recognizer = sr.Recognizer()

    speaker.say(f"{ASSISTANT_NAME} online. How can I help?")

    try:
        while True:
            if args.text:
                user_input = input("You: ").strip()
            else:
                user_input = listen_once(recognizer)
                if not user_input:
                    continue

                lower = user_input.lower()
                if WAKE_WORD in lower:
                    cleaned = lower.replace(WAKE_WORD, "", 1).strip(" ,:")
                    user_input = cleaned if cleaned else "Hello"

            if not user_input:
                continue

            if handle_local_command(user_input, speaker):
                continue

            messages.append({"role": "user", "content": user_input})

            response = client.chat.completions.create(
                model=model,
                messages=messages,
            )
            reply = (response.choices[0].message.content or "I didn't get a response.").strip()
            messages.append({"role": "assistant", "content": reply})

            speaker.say(reply)

    except SystemExit:
        pass
    finally:
        client.close()


if __name__ == "__main__":
    main()