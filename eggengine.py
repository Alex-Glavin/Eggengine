#------------------------------------------
#-----Eggengine----------------------------
#------------------------------------------
#-----Created by Dan-----------------------
#------------------------------------------
#------------------------------------------

def egg_engine():
  print("\n")
  TEXT_RED    = "\033[38;5;9m"
  TEXT_GREEN  = "\033[38;5;10m"
  TEXT_YELLOW = "\033[38;5;11m"
  TEXT_BLUE   = "\033[38;5;12m"
  TEXT_GOLD   = "\033[38;5;220m"
  TEXT_WHITE  = "\033[38;5;15m"
  RESET = "\033[0m"
  import importlib, help, time
  available_functions = {
    "Blob Gamble": [["main"],["Blob_Gamble.py"]],
    "Pixelquest": [["main"],["pixelquest.py"]],
    "Hangman":[["play_hangman"],["Hangman.py"]],
    "Maze": [["gameloop"],["maze"]],
    "Bulls and Cows": [["bull_cow"], ["bulls_and_cows.py"]],
    "dogfightgame":[["launch_dogfight"],["Dogfight.py"]],
    "clear": [],
  }
  func_names = []
  for i in available_functions: func_names.append(i)
  user_input = input(f"{TEXT_YELLOW}Welcome to EggEngine!🥚\n{RESET}{TEXT_GREEN}\n >>> ")
  if user_input.endswith(" /see file"):
    module = available_functions[user_input][1][0]
    print(module)
  elif user_input == "help": help.help(available_functions)
  elif user_input == "clear": clear_screen()
  elif user_input in available_functions.keys():
    module = importlib.import_module(available_functions[user_input][1][0])
    func_name = available_functions[user_input][0][0]
    print(f"{TEXT_BLUE}Opening {RESET}{TEXT_RED}{user_input}...{RESET}")
    getattr(module, func_name)()
  else: print(f"{TEXT_RED}Sorry. Item not found :({RESET}")

def clear_screen():
  print("\033[2J\033[H", end="")


  
