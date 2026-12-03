#------------------------------------------
#-----Planeclash---------------------------
#------------------------------------------
#-----Created by Ben-----------------------
#------------------------------------------
#------------------------------------------

import random
import time

# 30 Real Airlines with (Name, Rarity, Power [1-100], Fleet Size)
AIRLINES = [
    # --- LEGENDARY (Top tier global giants) ---
    {"name": "Emirates", "rarity": "Legendary", "power": 98, "fleet": 260},
    {"name": "Singapore Airlines", "rarity": "Legendary", "power": 99, "fleet": 145},
    {"name": "Qatar Airways", "rarity": "Legendary", "power": 98, "fleet": 255},
    {"name": "Delta Air Lines", "rarity": "Legendary", "power": 94, "fleet": 980},
    {"name": "American Airlines", "rarity": "Legendary", "power": 92, "fleet": 965},
    {"name": "JAL Japan Airlines", "rarity": "Legendary", "power": 92, "fleet": 234},
    # --- EPIC (Major international powerhouses) ---
    {"name": "Lufthansa", "rarity": "Epic", "power": 90, "fleet": 310},
    {"name": "British Airways", "rarity": "Epic", "power": 89, "fleet": 280},
    {"name": "United Airlines", "rarity": "Epic", "power": 91, "fleet": 950},
    {"name": "Air France", "rarity": "Epic", "power": 88, "fleet": 225},
    {"name": "ANA (All Nippon Airways)", "rarity": "Epic", "power": 93, "fleet": 215},
    {"name": "Cathay Pacific", "rarity": "Epic", "power": 90, "fleet": 180},
    {"name": "Turkish Airlines", "rarity": "Epic", "power": 89, "fleet": 380},
    {"name": "Qantas", "rarity": "Epic", "power": 87, "fleet": 135},
    # --- RARE (Strong regional & global carriers) ---
    {"name": "KLM Royal Dutch", "rarity": "Rare", "power": 84, "fleet": 115},
    {"name": "Japan Airlines", "rarity": "Rare", "power": 88, "fleet": 150},
    {"name": "Korean Air", "rarity": "Rare", "power": 86, "fleet": 160},
    {"name": "Swiss International", "rarity": "Rare", "power": 85, "fleet": 90},
    {"name": "Etihad Airways", "rarity": "Rare", "power": 86, "fleet": 95},
    {"name": "Virgin Atlantic", "rarity": "Rare", "power": 82, "fleet": 45},
    {"name": "Air Canada", "rarity": "Rare", "power": 81, "fleet": 200},
    {"name": "Ryanair", "rarity": "Rare", "power": 78, "fleet": 580},
    {"name": "Southwest Airlines", "rarity": "Rare", "power": 80, "fleet": 815},
    # --- COMMON (Budget, domestic, or smaller fleets) ---
    {"name": "easyJet", "rarity": "Common", "power": 74, "fleet": 330},
    {"name": "JetBlue", "rarity": "Common", "power": 76, "fleet": 290},
    {"name": "IndiGo", "rarity": "Common", "power": 77, "fleet": 360},
    {"name": "Alaska Airlines", "rarity": "Common", "power": 79, "fleet": 310},
    {"name": "Wizz Air", "rarity": "Common", "power": 71, "fleet": 205},
    {"name": "Spirit Airlines", "rarity": "Common", "power": 62, "fleet": 205},
    {"name": "Frontier Airlines", "rarity": "Common", "power": 64, "fleet": 140},
    {"name": "AirAsia", "rarity": "Common", "power": 73, "fleet": 215},
]

# Rarity weights so Legendary is harder to roll than Common
RARITY_WEIGHTS = {
    "Common": 45,
    "Rare": 30,
    "Epic": 18,
    "Legendary": 7,
}


def draw_airline(exclude_airline=None):
    """Randomly selects an airline based on rarity weights."""
    pool = [a for a in AIRLINES if a != exclude_airline]
    weights = [RARITY_WEIGHTS[a["rarity"]] for a in pool]
    return random.choices(pool, weights=weights, k=1)[0]


def calculate_overall(airline):
    """Calculates a combined battle score from Power and Fleet Size."""
    # Power is weighted heavily, plus a bonus for every 10 planes in the fleet
    return round(airline["power"] + (airline["fleet"] / 15), 1)


def print_card(title, airline, hide_stats=False):
    print(f"\n--- {title} ---")
    print(f"Airline:    {airline['name']}")
    print(f"Rarity:     {airline['rarity'].upper()}")
    if not hide_stats:
        print(f"⚡ Power:      {airline['power']} / 100")
        print(f"🛩️  Fleet Size: {airline['fleet']} aircraft")
        print(f"🏆 Overall:    {calculate_overall(airline)} pts")
    else:
        print("⚡ Power:      ???")
        print("🛩️  Fleet Size: ???")
    print("-" * 28)


def play_game():
    wins = 0
    losses = 0
    ties = 0

    print("  WELCOME TO AIRLINE CLASH! ")
    print("30 Airlines. 4 Rarities. Choose your stat")
    print("wisely to defeat the opponent airline!")

    while True:
        input("\nPress [ENTER] to spin for your airline...")
        print("Spinning the radar...", end="", flush=True)
        time.sleep(0.8)
        print(" LOCKED ON!")

        player_airline = draw_airline()
        opponent_airline = draw_airline(exclude_airline=player_airline)

        # Show player's airline and only the opponent's name & rarity
        print_card("YOUR AIRLINE", player_airline, hide_stats=False)
        print_card("OPPONENT AIRLINE", opponent_airline, hide_stats=True)

        # Let player choose battle category
        print("\nChoose your battle category:")
        print("  [1] ⚡ Power Rating")
        print("  [2] 🛩️  Fleet Size")
        print("  [3] 🏆 Overall Score (Power + Fleet Bonus)")

        choice = ""
        while choice not in ["1", "2", "3"]:
            choice = input("Enter 1, 2, or 3: ").strip()

        print("\nRevealing opponent stats and calculating battle...")
        time.sleep(1.0)
        print_card("OPPONENT FULL STATS", opponent_airline, hide_stats=False)

        if choice == "1":
            stat_name = "Power Rating"
            p_val = player_airline["power"]
            o_val = opponent_airline["power"]
        elif choice == "2":
            stat_name = "Fleet Size"
            p_val = player_airline["fleet"]
            o_val = opponent_airline["fleet"]
        else:
            stat_name = "Overall Score"
            p_val = calculate_overall(player_airline)
            o_val = calculate_overall(opponent_airline)

        print(f"\n⚔️  BATTLE ({stat_name}):")
        print(
            f"   {player_airline['name']} ({p_val})  VS  {opponent_airline['name']} ({o_val})"
        )
        time.sleep(0.6)

        if p_val > o_val:
            print(f"\n🎉 YOU WON! {player_airline['name']} dominates the skies!")
            wins += 1
        elif p_val < o_val:
            print(f"\n💥 YOU LOST! {opponent_airline['name']} outmatched you.")
            losses += 1
        else:
            print("\n🤝 IT'S A TIE! Both airlines share the airspace.")
            ties += 1

        print(f"\n📊 Record: {wins} Wins | {losses} Losses | {ties} Ties")

        again = input("\nPlay another round? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for flying with Airline Clash! Goodbye! ✈️")
            break


def main():
  play_game()
