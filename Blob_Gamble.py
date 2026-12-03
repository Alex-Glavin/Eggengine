import random
import json
import os
import tkinter as tk

def clear_screen():
  print("\033[2J\033[H", end="")


# Game Data
BLOB_TYPES = {
    "Blue_Blob": {
        "rarity": "Regular",
        "CoinsWon": 20,
        "enemyHp": 2,
        "color": "#00ffff",
    },
    "Orange_Blob": {
        "rarity": "Regular",
        "CoinsWon": 30,
        "enemyHp": 3,
        "color": "#ee7621",
    },
    "Green_Blob": {
        "rarity": "Common",
        "CoinsWon": 40,
        "enemyHp": 4,
        "color": "#66cd00",
    },
    "Purple_Blob": {
        "rarity": "Common",
        "CoinsWon": 50,
        "enemyHp": 5,
        "color": "#9b59b6",
    },
    "Shiny_Blue_Blob": {
        "rarity": "Rare",
        "CoinsWon": 25,
        "enemyHp": 10,
        "color": "#6495ed",
    },
    "Shiny_Orange_Blob": {
        "rarity": "Rare",
        "CoinsWon": 35,
        "enemyHp": 30,
        "color": "#ff8c00",
    },
    "King_Blob": {
        "rarity": "Legendary",
        "CoinsWon": 100,
        "enemyHp": 500,
        "color": "#eead0e",
    },
    "God_Blob": {
        "rarity": "Mythical",
        "CoinsWon": 500,
        "enemyHp": 7000,
        "color": "#fffaf0",
    },
}

RARITY_WEIGHTS = {
    "Blue_Blob": 50,
    "Orange_Blob": 25,
    "Green_Blob": 15,
    "Purple_Blob": 13,
    "Shiny_Blue_Blob": 3,
    "Shiny_Orange_Blob": 3,
    "King_Blob": 0.000005,
    "God_Blob": 0.00000001,
}


class BlobGambleApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Blob Gamble")
    self.root.geometry("360x450")
    self.root.configure(bg="#2c3e50")

    self.total_coins = 0

    # Header / Total Coins
    self.coins_header = tk.Label(
        root,
        text="Total Coins: 0",
        font=("Arial", 16, "bold"),
        bg="#2c3e50",
        fg="#f1c40f",
    )
    self.coins_header.pack(pady=15)

    # Canvas to draw the Blob
    self.canvas = tk.Canvas(
        root, width=150, height=150, bg="#34495e", highlightthickness=0
    )
    self.canvas.pack(pady=10)
    self.blob_shape = self.canvas.create_oval(
        25, 35, 125, 125, fill="#7f8c8d", outline=""
    )

    # Blob Info Labels
    self.name_label = tk.Label(
        root,
        text="Press Roll to start!",
        font=("Arial", 14, "bold"),
        bg="#2c3e50",
        fg="white",
    )
    self.name_label.pack(pady=5)

    self.rarity_label = tk.Label(
        root, text="Rarity: -", font=("Arial", 12), bg="#2c3e50", fg="#bdc3c7"
    )
    self.rarity_label.pack(pady=2)

    self.stats_label = tk.Label(
        root,
        text="Coins Won: - | Enemy HP: -",
        font=("Arial", 11),
        bg="#2c3e50",
        fg="#bdc3c7",
    )
    self.stats_label.pack(pady=2)

    # Buttons
    btn_frame = tk.Frame(root, bg="#2c3e50")
    btn_frame.pack(pady=25)

    self.roll_btn = tk.Button(
        btn_frame,
        text="Roll Blob",
        font=("Arial", 12, "bold"),
        bg="#27ae60",
        fg="white",
        width=12,
        command=self.roll_blob,
    )
    self.roll_btn.grid(row=0, column=0, padx=10)

    self.quit_btn = tk.Button(
        btn_frame,
        text="Quit",
        font=("Arial", 12, "bold"),
        bg="#c0392b",
        fg="white",
        width=10,
        command=root.destroy,
    )
    self.quit_btn.grid(row=0, column=1, padx=10)

  def roll_blob(self):
    blob_names = list(RARITY_WEIGHTS.keys())
    blob_weights = list(RARITY_WEIGHTS.values())

    chosen_blob = random.choices(blob_names, weights=blob_weights, k=1)[0]
    blob_info = BLOB_TYPES[chosen_blob]

    rarity = blob_info["rarity"]
    enemy_hp = blob_info["enemyHp"]
    coins_won = blob_info["CoinsWon"]
    color = blob_info["color"]

    # Update total coins
    self.total_coins += coins_won
    self.coins_header.config(text=f"Total Coins: {self.total_coins}")

    # Update Canvas visual
    self.canvas.itemconfig(self.blob_shape, fill=color)

    # Update Labels (clean up underscores for display)
    display_name = chosen_blob.replace("_", " ")
    self.name_label.config(text=f"A {display_name} appeared!", fg=color)
    self.rarity_label.config(text=f"Rarity: {rarity}")
    self.stats_label.config(
        text=f"Coins Won: +{coins_won}  |  Enemy HP: {enemy_hp}"
    )

def main():
  root = tk.Tk()
  app = BlobGambleApp(root)
  root.mainloop()
  print("Loaded ")
  

