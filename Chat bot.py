import tkinter as tk
import webbrowser
import winsound
def generate_response(user_input):
    user_input = user_input.lower()
    if user_input == "q" or user_input == "ض":
        root.destroy()
        return "Goodbye! 👋"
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
def add_bubble(text, sender):
    if sender == "user":
        bubble_bg = "#DCF8C6"  
        anchor = "e"
        padx = (60, 10)
        justify = "right"
        fg_color = "#000000"
    else:
        bubble_bg = "#FFFFFF" 
        anchor = "w"
        padx = (10, 60)
        justify = "left"
        fg_color = "#000000"
    bubble = tk.Label(chat_frame, text=text, bg=bubble_bg, font=("Segoe UI", 12), wraplength=320, justify=justify, padx=10, pady=7, fg=fg_color)
    bubble.pack(anchor=anchor, pady=4, padx=padx)
def send_message():
    user_msg = user_input.get("1.0", tk.END).strip()
    if user_msg == "":
        return
    add_bubble(user_msg, "user")
    play_send_sound()
    bot_reply = generate_response(user_msg)
    add_bubble(bot_reply, "bot")
    canvas.update_idletasks()
    canvas.yview_moveto(1.0)
    user_input.delete("1.0", tk.END)
root = tk.Tk()
root.title("Chatbot - WhatsApp Style")
root.geometry("500x700")
root.configure(bg="#ECE5DD")
canvas = tk.Canvas(root, bg="#ECE5DD", highlightthickness=0)
scrollbar = tk.Scrollbar(root, command=canvas.yview)
chat_frame = tk.Frame(canvas, bg="#ECE5DD")
chat_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=chat_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)
canvas.pack(side="top", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")
input_frame = tk.Frame(root, bg="#ECE5DD", pady=10)
user_input = tk.Text(input_frame, font=("Segoe UI", 13), height=2, width=40, bd=0, bg="#FFFFFF", fg="#000000", insertbackground="black", wrap="word", relief="solid")
user_input.pack(side="left", fill="both", expand=True, padx=(10, 5))
user_input.bind("<Return>", lambda event: (send_message(), "break"))
send_button = tk.Button(input_frame, text="Send", font=("Segoe UI", 12, "bold"), bg="#25D366", fg="white", activebackground="#128C7E", bd=0, relief="flat", padx=15, pady=6, command=send_message)
send_button.pack(side="right", padx=(5, 10))
input_frame.pack(side="bottom", fill="x")
root.mainloop()