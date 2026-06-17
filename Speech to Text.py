import speech_recognition as sr

r = sr.Recognizer()

while True:
    try:
        with sr.Microphone() as source:
            print("Listening...")

            r.adjust_for_ambient_noise(source, duration=1)

            audio = r.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            text = r.recognize_google(audio)
            text = text.lower()

            print("You said:", text)

            if "exit" in text:
                print("Exiting program...")
                break

    except sr.WaitTimeoutError:
        print("No speech detected.")

    except sr.UnknownValueError:
        print("Could not understand audio.")

    except sr.RequestError as e:
        print(f"Google Speech Recognition error: {e}")

    except KeyboardInterrupt:
        print("Program terminated.")
        break