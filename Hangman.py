import random
import json
import os
import tkinter as tk

def clear_screen():
  print("\033[2J\033[H", end="")

def play_hangman():
    words = [
        "python", "developer", "algorithm", "keyboard", "function",
        "variable", "terminal", "database", "network", "software","apple", "bread", "chair", "dance", "earth", "flame", "grape", "house", "image", "juice",
    "knife", "lemon", "money", "night", "ocean", "paint", "queen", "river", "smile", "table",
    "uncle", "voice", "water", "youth", "zebra", "amber", "beach", "cloud", "dream", "eagle",
    "frost", "ghost", "heart", "island", "jacket", "kitten", "ladder", "market", "nature", "orange",
    "pencil", "rabbit", "school", "ticket", "bottle", "camera", "dinner", "engine", "family", "garden",
    "hammer", "insect", "jungle", "kidney", "lawyer", "mirror", "number", "office", "palace", "rocket",
    "season", "tomato", "valley", "window", "yellow", "butter", "castle", "dragon", "energy", "finger",
    "guitar", "helmet", "icicle", "jigsaw", "knight", "lizard", "monkey", "needle", "oyster", "pirate",
    "quartz", "ribbon", "shadow", "turtle", "velvet", "wallet", "yogurt", "zipper", "bridge", "cheese",
    "donkey", "flower", "gloves", "handle", "income", "jockey", "kettle", "laptop", "magnet", "napkin",
    "onion", "pillow", "quilt", "radish", "silver", "thread", "unique", "violin", "whistle", "yacht",
    "alarm", "baker", "candy", "daisy", "elbow", "fairy", "giant", "honey", "ivory", "jelly",
    "koala", "lucky", "magic", "nurse", "olive", "panda", "quiet", "radio", "snake", "tiger",
    "urban", "virus", "whale", "xenon", "yeast", "zesty", "actor", "beast", "cabin", "delta",
    "empty", "feast", "globe", "habit", "index", "jolly", "karma", "laser", "medal", "noble",
    "orbit", "pearl", "quest", "radar", "solar", "toast", "unity", "valid", "wheat", "angel",
    "block", "clock", "drill", "event", "field", "glass", "horse", "input", "joint", "label",
    "match", "north", "order", "peace", "quick", "round", "scale", "train", "under", "value",
    "watch", "blank", "craft", "doubt", "equal", "floor", "grade", "heavy", "inner", "judge",
    "known", "light", "motor", "novel", "other", "plant", "ready", "shape", "track", "upper",
    "vital", "world", "board", "clean", "depth", "entry", "fresh", "green", "human", "issue",
    "large", "metal", "noise", "owner", "power", "reach", "solid", "truck", "usual", "white",
    "brain", "clear", "draft", "error", "front", "group", "hotel", "limit", "model", "offer",
    "panel", "reply", "sound", "trust", "wheel", "brand", "close", "drive", "extra", "fruit",
    "guard", "local", "month", "party", "right", "space", "truth", "whole", "brick", "coach",
    "early", "faith", "guess", "layer", "music", "phase", "river", "speed", "union", "woman",
    "brief", "coast", "exist", "fault", "guide", "learn", "paper", "phone", "scene", "sport",
    "wrong", "broad", "colour", "design", "expect", "flight", "health", "lesson", "nation", "person",
    "result", "screen", "summer", "winter", "author", "beauty", "canvas", "danger", "effect", "forest",
    "growth", "impact", "letter", "nature", "player", "return", "search", "system", "artist", "border",
    "centre", "degree", "effort", "friend", "ground", "island", "living", "object", "pocket", "review",
    "secret", "target", "attack", "bottom", "chance", "demand", "escape", "future", "handle", "leader",
    "manner", "option", "police", "reward", "select", "theory", "branch", "choice", "detail", "estate",
    "global", "height", "length", "master", "origin", "policy", "safety", "senior", "thread", "breath",
    "circle", "device", "export", "golden", "hidden", "liquid", "member", "output", "prince", "sample",
    "series", "travel", "budget", "client", "dinner", "fabric", "header", "hungry", "little", "memory",
    "parent", "profit", "scheme", "single", "visual", "button", "coffee", "direct", "factor", "honest",
    "impact", "locked", "method", "period", "public", "school", "smooth", "volume", "campus", "column",
    "doctor", "famous", "horror", "income", "luxury", "minute", "permit", "record", "second", "social",
    "wealth", "carbon", "comedy", "dollar", "father", "hybrid", "indoor", "manual", "mobile", "person",
    "region", "secure", "speech", "weight", "career", "common", "double", "female", "ignore", "infant",
    "margin", "modern", "phrase", "relief", "select", "spirit", "wonder", "carpet", "cookie", "driver",
    "figure", "import", "injury", "marine", "moment", "planet", "remove", "sensor", "square", "writer",
    "casual", "copper", "editor", "filter", "inform", "insect", "market", "motion", "player", "repair",
    "server", "status", "yellow", "caught", "corner", "empire", "finish", "invest", "inside", "master",
    "museum", "poetry", "report", "shadow", "stream", "active", "cereal", "cotton", "energy", "flight",
    "jacket", "intent", "medium", "narrow", "pocket", "rescue", "signal", "street", "animal", "charge",
    "county", "engine", "flower", "knight", "island", "member", "native", "powder", "retail", "silver",
    "string", "annual", "cheese", "course", "enough", "forest", "ladder", "joyful", "memory", "nature",
    "prefer", "return", "simple", "studio", "answer", "cherry", "create", "entire", "friend", "launch"
    ]

    secret_word = random.choice(words).upper()
    guessed_letters = set()
    lives = 6

    print("\nWelcome to Hangman!")

    while lives > 0:
        display_word = [letter if letter in guessed_letters else "_" for letter in secret_word]
        print("-" * 30)
        print("Word: " + " ".join(display_word))
        print(f"Guessed letters: {', '.join(sorted(guessed_letters)) if guessed_letters else 'None'}")
        print(f"Lives remaining: {lives}")

        guess = input("\nGuess a letter: ").strip().upper()
        if guess == ("CheatCode"):
          lives += 26
        if len(guess) != 1 or not guess.isalpha():
            print(">> Please enter a single valid letter.")
            continue
          
        if guess in guessed_letters:
            print(f">> You already guessed '{guess}'. Try another letter.")
            continue

        guessed_letters.add(guess)

        if "_" not in display_word:
              print(f"\nCongratulations! You guessed the word: {secret_word}")
              break
        
        if guess in secret_word:
            print(f">> Good job! '{guess}' is in the word.")
        else:
            lives -= 1
            print(f">> Sorry, '{guess}' is not in the word.")

        clear_screen()

    if lives == 0:
        print("-" * 30)
        print(f"Game Over! The word was: {secret_word}")

    wannaplay=input("Would you like to play again? ")
    if wannaplay!="no".lower():
      play_hangman()

def main():
  play_hangman()
