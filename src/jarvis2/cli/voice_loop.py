"""Voice chat loop for jarvis2. Allows speaking to the AI via microphone."""

import os
import io
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="Jarvis2 Voice Loop")
    parser.add_argument("--agent", default="orchestrator", help="Agent to use")
    parser.add_argument("--tts", default="openai_tts", help="TTS backend to use")
    args = parser.parse_args()

    try:
        import speech_recognition as sr
        import pygame
    except ImportError:
        print("Required dependencies missing. Run:")
        print("uv pip install SpeechRecognition pyaudio pygame")
        sys.exit(1)

    from jarvis2.core.registry import AgentRegistry, TTSRegistry

    AgentClass = AgentRegistry.get(args.agent)
    if not AgentClass:
        print(f"Agent '{args.agent}' not found.")
        sys.exit(1)
        
    TTSClass = TTSRegistry.get(args.tts)
    if not TTSClass:
        print(f"TTS backend '{args.tts}' not found. Available: {TTSRegistry.keys()}")
        sys.exit(1)

    agent = AgentClass()
    tts = TTSClass()
    
    recognizer = sr.Recognizer()
    pygame.mixer.init()
    
    print(f"[*] Voice loop started! Agent: {args.agent} | TTS: {args.tts}")
    print("[*] Speak into your microphone. Say 'exit' or 'quit' to stop.")

    with sr.Microphone() as source:
        # Adjust for ambient noise once
        print("[*] Calibrating for ambient noise... Please wait.")
        recognizer.adjust_for_ambient_noise(source, duration=2)
        print("[*] Ready!")

        while True:
            print("\n[🎙️] Listening...")
            try:
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)
                # Using Google STT as it requires no setup
                text = recognizer.recognize_google(audio)
                print(f"[👤 You]: {text}")
                
                if text.lower() in ["exit", "quit", "stop listening", "goodbye"]:
                    print("[*] Exiting voice loop.")
                    break
                    
                print(f"[🤖 Jarvis] Thinking...")
                # Run the agent
                result = agent.run(text)
                response_text = result.content
                print(f"[🤖 Jarvis]: {response_text}")
                
                print("[🔊] Speaking...")
                tts_result = tts.synthesize(response_text)
                
                pygame.mixer.music.load(io.BytesIO(tts_result.audio))
                pygame.mixer.music.play()
                while pygame.mixer.music.get_busy():
                    pygame.time.Clock().tick(10)
                
            except sr.WaitTimeoutError:
                pass # Continue listening
            except sr.UnknownValueError:
                print("[*] Could not understand audio.")
            except sr.RequestError as e:
                print(f"[!] Could not request results from STT service: {e}")
            except Exception as e:
                print(f"[!] Error: {e}")

if __name__ == "__main__":
    main()
