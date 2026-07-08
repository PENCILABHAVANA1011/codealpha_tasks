import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("💬 Bhavana's Chatbot")
app.geometry("600x500")

# Function
def send_message(event=None):
    user_input = entry.get().lower()

    if user_input == "":
        return

    if user_input == "hello":
        response = "Hi! Nice to meet you 😊"
    elif user_input == "how are you":
        response = "I'm doing great. How about you?"
    elif user_input == "what is your name":
        response = "I am Bhavana's Chatbot 🤖"
    elif user_input == "who created you":
        response = "I was created by Bhavana ❤️"
    elif user_input in ["thanks", "thank you"]:
        response = "You're welcome 😊"
    elif user_input == "help":
        response = "Commands:\nhello\nhow are you\nwhat is your name\nwho created you\nthanks\nbye"
    elif user_input == "bye":
        response = "Goodbye! Have a great day 👋"
    else:
        response = "Sorry, I don't understand."

    chat_box.insert("end", f"You: {user_input}\n")
    chat_box.insert("end", f"Bot: {response}\n\n")
    chat_box.see("end")

    entry.delete(0, "end")


def clear_chat():
    chat_box.delete("1.0", "end")


# Title
title = ctk.CTkLabel(app, text="💬 Bhavana's Chatbot", font=("Arial", 24))
title.pack(pady=10)

# Chat area
chat_box = ctk.CTkTextbox(app, width=550, height=320)
chat_box.pack(pady=10)

# Input field
entry = ctk.CTkEntry(app, width=400, placeholder_text="Type your message...")
entry.pack(pady=10)

# Enter key support
entry.bind("<Return>", send_message)

# Buttons
send_btn = ctk.CTkButton(app, text="Send", command=send_message)
send_btn.pack(pady=5)

clear_btn = ctk.CTkButton(app, text="Clear Chat", command=clear_chat)
clear_btn.pack()

app.mainloop()