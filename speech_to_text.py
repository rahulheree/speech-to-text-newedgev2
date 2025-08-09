from dotenv import load_dotenv
load_dotenv()
import time
import asyncio
import speech_recognition as sr
from dotenv import load_dotenv

load_dotenv()

from ai_agent.service import analyze_profile

import speech_recognition as sr
import time
import asyncio

from ai_agent.service import analyze_profile
async def listen_for_speech():
    recognizer = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Listening... Speak now!")
        
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)            
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
            
        except sr.WaitTimeoutError:
            print("No speech detected within timeout")
            return None
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return None

async def process_speech(text: str):
    if text:
        result = await analyze_profile(text)
        print("\n" + "="*80)
        print("🔍 TOP RESULTS".center(80))
        print("="*80 + "\n")
        
        sorted_queries = sorted(
            result.queries_response, 
            key=lambda x: x.query_rank, 
            reverse=True
        )      

        for i, query in enumerate(sorted_queries, 1):
            print(f"📰 ITEM #{i}")
            print(f"Importance: {'🔴' * (query.query_rank // 2)}") 
            print(f"Rank: {query.query_rank}/10")
            print("-" * 40)
            print(f"{query.query_information}")
            print("\n")
        
        print("="*80 + "\n")

async def main():
    print("Speech to Text Demo")
    print("Press Ctrl+C to exit")
    
    while True:
        try:
            text = await listen_for_speech()
            if text:
                await process_speech(text)
            time.sleep(0.1) 
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break

if __name__ == "__main__":
    asyncio.run(main())