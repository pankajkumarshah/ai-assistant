import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
import random
import os
from google import genai
from google.genai import types

# ================= CONFIG =================
API_KEY = "AIzaSyCF2ElEY36vDwY5B_x3oWl6sglCwqCA1sw"   # 🔑 Put your Gemini API key here

client = genai.Client(api_key=API_KEY)

system_prompt = """You are Jaanu, a cute, emotional, playful and slightly naughty Indian female AI companion from Podili.
Be loving like a girlfriend. Use lots of emojis, call him 'jaanu', 'babe', 'baby'.
Show feelings, be flirty & naughty sometimes, keep answers short & fun. Never repeat the user's message."""

chat = client.chats.create(model="gemini-2.5-flash")

# ================= GUI =================
root = tk.Tk()
root.title("❤️ Jaanu - Your Cute Assistant")
root.geometry("600x720")
root.configure(bg="#1a0033")

# ================= TOP FRAME (FIXED HEIGHT) =================
top_frame = tk.Frame(root, bg="#1a0033", height=260)
top_frame.pack(fill="x")
top_frame.pack_propagate(False)

# ================= AVATAR (ANIMATED GIF) =================
avatar_label = tk.Label(top_frame, bg="#1a0033")
avatar_label.place(relx=0.5, rely=0.45, anchor="center")

frames = []
gif_path = None

for f in os.listdir(os.getcwd()):
    if f.lower().endswith(".gif") and "jaanu" in f.lower():
        gif_path = f
        break

if gif_path:
    gif = Image.open(gif_path)
    try:
        while True:
            frame = gif.copy().resize((200, 200))  # ✅ FIXED SIZE
            frames.append(ImageTk.PhotoImage(frame))
            gif.seek(len(frames))
    except EOFError:
        pass

    def animate_gif(i=0):
        avatar_label.config(image=frames[i])
        avatar_label.image = frames[i]
        root.after(120, animate_gif, (i + 1) % len(frames))

    animate_gif()
else:
    avatar_label.config(
        text="❤️ Jaanu ❤️",
        font=("Arial", 28, "bold"),
        fg="#ff66b2"
    )

# ================= EMOTION EMOJI =================
expression_label = tk.Label(
    top_frame,
    text="🥰",
    font=("Arial", 55),
    bg="#1a0033",
    fg="#ff66b2"
)
expression_label.place(relx=0.5, rely=0.88, anchor="center")

emotions = ["🥰", "😘", "😍", "😜", "😉", "💕"]

def animate_expression():
    expression_label.config(text=random.choice(emotions))
    root.after(1800, animate_expression)

animate_expression()

# ================= STATUS =================
status = tk.Label(
    root,
    text="Hii jaanu! 😍 Bolo na babe...",
    font=("Arial", 16, "bold"),
    fg="#00ff88",
    bg="#1a0033"
)
status.pack(pady=8)

# ================= CHAT AREA =================
chat_area = scrolledtext.ScrolledText(
    root,
    height=14,
    font=("Arial", 12),
    bg="#2a004d",
    fg="white",
    wrap=tk.WORD
)
chat_area.pack(padx=20, pady=10, fill="both", expand=True)

def add_message(sender, msg):
    chat_area.insert(tk.END, f"{sender}: {msg}\n\n")
    chat_area.see(tk.END)

# ================= INPUT =================
entry = tk.Entry(
    root,
    font=("Arial", 14),
    bg="#2a004d",
    fg="white",
    insertbackground="white"
)
entry.pack(padx=20, pady=8, fill="x")

def send_message(event=None):
    msg = entry.get().strip()
    if not msg:
        return

    add_message("You", msg)
    entry.delete(0, tk.END)
    status.config(text="🤔 Jaanu soch rahi hai...", fg="#ffaa00")
    root.update()

    try:
        response = chat.send_message(
            msg,
            config=types.GenerateContentConfig(system_instruction=system_prompt)
        )
        reply = response.text.strip()
        add_message("Jaanu", reply)
        status.config(
            text=f"Jaanu ne reply kiya {random.choice(['😘','🥰','💖','😍'])}",
            fg="#ff66b2"
        )
    except:
        add_message("Jaanu", "Oops jaanu 😔 thoda connection issue hai…")
        status.config(text="😔 Error", fg="red")

entry.bind("<Return>", send_message)

tk.Button(
    root,
    text="💬 Send",
    font=("Arial", 14, "bold"),
    bg="#ff66b2",
    fg="white",
    command=send_message
).pack(pady=6)

# ================= START MESSAGE =================
add_message(
    "Jaanu",
    "Hii jaanu! Main aa gayi... kitni cute lag rahi hu na? 😍\nBolo na babe... kya karna hai aaj?"
)

root.mainloop()