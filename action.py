import webbrowser
import os

def do_action(command):
    if "open youtube" in command:
        webbrowser.open("https://youtube.com")

    elif "open google" in command:
        webbrowser.open("https://google.com")

    elif "open vscode" in command:
        os.system("code")

    else:
        return False

    return True