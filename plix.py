from openai import OpenAI
import pyttsx3

# -------- OPENAI CLIENT --------
client = OpenAI(api_key="YOUR_API_KEY")
# -------- VOICE --------
engine = pyttsx3.init()
engine.setProperty("rate", 175)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -------- AI BRAIN --------
def ask_plix(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are PLIX, a smart personal AI assistant like Jarvis."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# -------- MAIN LOOP --------
def activate_plix():
    speak("Plix activated. How can I help you?")

    while True:
        user_input = input("You: ")

        if user_input.lower() in ["exit", "quit", "shutdown"]:
            speak("Shutting down. Goodbye.")
            break

        reply = ask_plix(user_input)
        print("Plix:", reply)
        speak(reply)

# -------- START --------
activate_plix()