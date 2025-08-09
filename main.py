import os
import time
import asyncio
import speech_recognition as sr
from dotenv import load_dotenv

from ai_agent.service import analyze_profile  # assumes service.py is inside ai_agent/

load_dotenv()  # Load .env file if available

OPENAI_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_KEY:
    raise EnvironmentError(" OPENAI_API_KEY is not set. Please set it in .env or environment variables.")


async def listen_and_process():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n Speak now...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            text = recognizer.recognize_google(audio)
            print(f"\n You said: {text}")
        except sr.WaitTimeoutError:
            print("⏱️ No speech detected.")
            return
        except sr.UnknownValueError:
            print("Could not understand audio.")
            return
        except sr.RequestError as e:
            print(f" API error: {e}")
            return

    result = await analyze_profile(text)

    print("\n" + "=" * 80)
    print(" AI AGENT RESULTS".center(80))
    print("=" * 80 + "\n")

    sorted_queries = sorted(result.queries_response, key=lambda x: x.query_rank, reverse=True)
    for i, q in enumerate(sorted_queries, 1):
        print(f" RESULT #{i}")
        print(f"Rank: {q.query_rank}/10 {'' * (q.query_rank // 2)}")
        print(f"Info: {q.query_information}\n")
    print("=" * 80 + "\n")


async def main():
    print(" Voice AI Agent is running (Press Ctrl+C to exit)")
    while True:
        try:
            await listen_and_process()
            time.sleep(0.2)
        except KeyboardInterrupt:
            print("\n Exiting...")
            break


if __name__ == "__main__":
    asyncio.run(main())
