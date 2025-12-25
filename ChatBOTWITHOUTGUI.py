import webbrowser
import winsound

def generate_response(user_input):
    user_input = user_input.lower()
    if user_input == "q" or user_input == "ض":
        print("Goodbye! 👋")
        exit()
    if "facebook" in user_input or "فيسبوك" in user_input:
        webbrowser.open("https://www.facebook.com")
        return "فتحنا فيسبوك ✔️"
    elif "youtube" in user_input or "يوتيوب" in user_input:
        webbrowser.open("https://www.youtube.com")
        return "فتحنا يوتيوب ✔️"
    elif "google" in user_input or "جوجل" in user_input:
        webbrowser.open("https://www.google.com")
        return "فتحنا جوجل ✔️"
    elif "instagram" in user_input or "انستجرام" in user_input:
        webbrowser.open("https://www.instagram.com")
        return "فتحنا انستجرام ✔️"
    elif "tiktok" in user_input or "تيك توك" in user_input:
        webbrowser.open("https://www.tiktok.com")
        return "فتحنا تيك توك ✔️"
    if "مرحبا" in user_input or "ازيك" in user_input:
        return "أهلاً وسهلاً! 😊"
    elif "اخبارك" in user_input or "عامل ايه" in user_input:
        return "الحمد لله تمام، وإنت؟"
    elif "مع السلامة" in user_input or "باي" in user_input:
        return "مع السلامة! 👋"
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! 👋"
    elif "how are you" in user_input:
        return "I'm good! What about you?"
    elif "bye" in user_input:
        return "Goodbye! Take care!"
    return "مش فاهمك، جرب تكتب (فيسبوك، مرحبا، hello ...) 😅"

def play_send_sound():
    winsound.MessageBeep(winsound.MB_ICONASTERISK)

def main():
    print("مرحبا! اكتب رسالتك أو اكتب 'q' للخروج.")
    while True:
        user_msg = input("أنت: ").strip()
        if not user_msg:
            continue
        play_send_sound()
        bot_reply = generate_response(user_msg)
        print("بوت:", bot_reply)

if __name__ == "__main__":
    main()
