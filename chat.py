import tkinter as tk
from tkinter import messagebox, scrolledtext
import json, os, random
from datetime import datetime

COLORS = ["#e74c3c", "#2ecc71", "#f39c12", "#3498db", "#9b59b6", "#1abc9c"]
accounts = json.load(open("users.json")) if os.path.exists("users.json") else {}

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("JuiceMind Group Chat")
        self.root.geometry("500x550")
        self.user = None
        self.show_login()

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    
    def show_login(self):
        self.clear_window()
        tk.Label(self.root, text="Group Chat Login", font=("Arial", 16, "bold")).pack(pady=30)

        tk.Label(self.root, text="Username:").pack()
        self.user_entry = tk.Entry(self.root, font=("Arial", 12))
        self.user_entry.pack(pady=5)

        tk.Label(self.root, text="Password:").pack()
        self.pwd_entry = tk.Entry(self.root, show="*", font=("Arial", 12))
        self.pwd_entry.pack(pady=5)

        tk.Button(self.root, text="Sign In / Create Account", command=self.login, bg="#3498db", fg="white", font=("Arial", 11)).pack(pady=20)
        self.pwd_entry.bind("<Return>", lambda e: self.login())

    def login(self):
        user = self.user_entry.get().strip()
        pwd = self.pwd_entry.get().strip()
        if not user or not pwd:
            messagebox.showwarning("Oops", "Enter both username and password.")
            return

        if user not in accounts:
            accounts[user] = {"pwd": pwd, "color": random.choice(COLORS)}
            json.dump(accounts, open("users.json", "w"))
            messagebox.showinfo("Welcome", f"New account created for {user}!")
        elif accounts[user]["pwd"] != pwd:
            messagebox.showerror("Error", "Wrong password!")
            return

        self.user = user
        self.show_chat()

    #MAIN CHAT sCREEN
    def show_chat(self):
        self.clear_window()

        # Top Bar
        top = tk.Frame(self.root)
        top.pack(fill=tk.X, padx=10, pady=5)
        tk.Label(top, text=f"Logged in as: {self.user}", fg=accounts[self.user]["color"], font=("Arial", 11, "bold")).pack(side=tk.LEFT)
        tk.Button(top, text="Switch User", command=self.show_login).pack(side=tk.RIGHT)

        
        self.chat_box = scrolledtext.ScrolledText(self.root, state="disabled", wrap=tk.WORD, font=("Arial", 10))
        self.chat_box.pack(expand=True, fill=tk.BOTH, padx=10, pady=5)

        
        for u, info in accounts.items():
            self.chat_box.tag_config(u, foreground=info["color"], font=("Arial", 10, "bold"))
        self.chat_box.tag_config("dm", foreground="#8e44ad", font=("Arial", 10, "italic"))

        # Message Input Bar
        bottom = tk.Frame(self.root)
        bottom.pack(fill=tk.X, padx=10, pady=10)
        self.msg_entry = tk.Entry(bottom, font=("Arial", 11))
        self.msg_entry.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))
        self.msg_entry.bind("<Return>", lambda e: self.send_message())
        self.msg_entry.focus()

        tk.Button(bottom, text="Send", command=self.send_message, bg="#2ecc71", fg="white", width=8).pack(side=tk.RIGHT)

        self.load_history()

    def append_display(self, text, tag=None):
        self.chat_box.config(state="normal")
        self.chat_box.insert(tk.END, text, tag)
        self.chat_box.config(state="disabled")
        self.chat_box.see(tk.END)

    def load_history(self):
        self.chat_box.config(state="normal")
        self.chat_box.delete("1.0", tk.END)
        self.chat_box.config(state="disabled")

        
        if os.path.exists("chat.txt"):
            with open("chat.txt") as f:
                for line in f.readlines()[-15:]:
                    self.render_line(line)

        
        dm_file = f"dm_{self.user}.txt"
        if os.path.exists(dm_file):
            self.append_display("\n--- YOUR PRIVATE DMs ---\n", "dm")
            with open(dm_file) as f:
                for line in f:
                    self.append_display(line, "dm")

    def render_line(self, line):
        
        for u in accounts:
            if f"] {u}:" in line or f"] * {u} " in line:
                parts = line.split(u, 1)
                self.append_display(parts[0])
                self.append_display(u, u)
                self.append_display(parts[1])
                return
        self.append_display(line)

    def send_message(self):
        msg = self.msg_entry.get().strip()
        if not msg:
            return
        self.msg_entry.delete(0, tk.END)
        now = datetime.now().strftime("%H:%M")

        if msg == "/users":
            messagebox.showinfo("Registered Users", ", ".join(accounts.keys()))
        elif msg == "/clear":
            open("chat.txt", "w").close()
            self.load_history()
        elif msg.startswith("/me "):
            line = f"[{now}] * {self.user} {msg[4:]}\n"
            open("chat.txt", "a").write(line)
            self.render_line(line)
        elif msg.startswith("/dm "):
            parts = msg.split(" ", 2)
            if len(parts) < 3 or parts[1] not in accounts:
                messagebox.showwarning("DM Error", "Usage: /dm <valid_username> <message>")
            else:
                target, dm_text = parts[1], parts[2]
                open(f"dm_{target}.txt", "a").write(f"[{now}] [DM from {self.user}]: {dm_text}\n")
                messagebox.showinfo("Sent", f"Secret DM sent to {target}!")
        else:
            line = f"[{now}] {self.user}: {msg}\n"
            open("chat.txt", "a").write(line)
            self.render_line(line)

def start_chat():
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()

if __name__ == "__main__":
    start_chat()
