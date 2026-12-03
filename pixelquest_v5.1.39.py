#--------------------------------------------
#-----PixelQuest Version 5.1.39--------------
#--------------------------------------------
#-----Created:       25 Nov 2026 | 15:08-----
#-----Last modified: 03 Dec 2026 | 12:49-----
#--------------------------------------------
#-----Created by Dan-------------------------
#--------------------------------------------
#--------------------------------------------

#--------------------------------------------
#-----Updates--------------------------------
#--------------------------------------------

#-----v5.1-----------------------------------
#-1---Imported tkinter, random---------------
#-2---Added load_tkinter---------------------
#-3---Added add_button-----------------------
#-4---Added start_pixelquest-----------------
#-5---Added add_label------------------------
#-6---Added close_screen---------------------
#-7---Added text_colours---------------------
#-8---New function - time since start--------
#-9---Added textbox--------------------------
#-10--Added destroy_button-------------------
#-11--Changed add_button->add_button_regular-
#-12--Changed add_button_side->add_button----
#-13--Updated code, button-------------------
#-14--Added lambda into the loading button---
#-15--Assigned the add_button to a variable--
#-16--Added get_time-------------------------
#-17--Added destroy_label--------------------
#-18--Assigned destroy_textbox---------------
#-19--Added textbox_submit-------------------
#-20--Added submit within textbox_submit-----
#-21--Modified textbox_submit----------------
#-22--Fixed textbox_submit-------------------
#-23--Added add_button_at--------------------
#-24--Added section Key inputs---------------
#-25--Added add_canvas-----------------------
#-26--Added remove_everything----------------
#-27--Fixed all errors-----------------------
#-28--Fixed the textbox and submit func------
#-29--Added draw_screen----------------------
#-30--Added draw_screen_button---------------
#-31--Added more screen variables------------
#-32--Added maps from PixelQuest v3.1.5.3----
#-33--Fixed all bugs-------------------------
#-34--Added movement with blue square--------
#-35--Added name label on gameloop-----------
#-36--Slowed down gameloop to 5fps-----------
#-37--Added audio files for sound effects----
#-38--Added map capabilities-----------------
#-39--Fixed audio bugs with emulator---------

#--------------------------------------------
#-----Tkinter--------------------------------
#--------------------------------------------
#-----Colours:-------------------------------
#-----RED:   For error or important----------
#-----BLUE:  For normal processes------------
#--------------------------------------------
#--------------------------------------------
#--------------------------------------------

def load_tkinter():
  global window, start_time, top_frame, bottom_frame, version, screen_height, screen_width, tk, t, r, pygame
  version = "5.1.37"
  text_colours()
  import time
  start_time = time.time()
  import tkinter as tk
  time = get_time()
  print(f"{TEXT_YELLOW}Loaded Tkinter {time:.3f}{RESET}")
  import time as t
  time = get_time()
  print(f"{TEXT_YELLOW}Loaded Time {time:.3f}{RESET}")
  import random as r
  time = get_time()
  print(f"{TEXT_YELLOW}Loaded Random {time:.3f}")
  import pygame as pygame
  time = get_time()
  print(f"\n{TEXT_YELLOW}Loaded Pygame {time:.3f}{RESET}")
  play_audio_init()
  window = tk.Tk()
  window.geometry("800x600")
  top_frame = tk.Frame(window)
  top_frame.pack(side="top", fill="x")
  bottom_frame = tk.Frame(window)
  bottom_frame.pack(side="bottom", fill="x")
  now_time = t.time()
  time_from_start = now_time - start_time
  window.title(version)
  screen_width = window.winfo_screenwidth()
  screen_height = window.winfo_screenheight()
  print(f"{TEXT_YELLOW}Finished Loading {time_from_start:.3f} \n{RESET}")

def text_colours():
  global TEXT_RED, TEXT_GREEN, TEXT_YELLOW, TEXT_BLUE, TEXT_GOLD, TEXT_WHITE, RESET
  TEXT_RED    = "\033[38;5;9m"
  TEXT_GREEN  = "\033[38;5;10m"
  TEXT_YELLOW = "\033[38;5;11m"
  TEXT_BLUE   = "\033[38;5;12m"
  TEXT_GOLD   = "\033[38;5;220m"
  TEXT_WHITE  = "\033[38;5;15m"
  RESET = "\033[0m"
  
def add_button_regular(btn_txt, run_command, colour):
  button = tk.Button(window, text=btn_txt, command=run_command)
  if colour != None:
    button.configure(bg=colour)
  button.pack()
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Button rendered {colour}: '{btn_txt}' {time_from_start:.3f}{RESET}")
  return button

def add_button(btn_txt, run_command):
  global add_btn
  button = tk.Button(text=btn_txt, command=run_command)
  button.pack()
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Button(side) rendered: '{btn_txt}' {time_from_start:.3f}{RESET}")
  add_btn = True
  return button

def add_button_at(btn_txt, run_command, x, y):
  button = tk.Button(text=btn_txt, command=run_command)
  button.place(x=x, y=y)
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Button(x,y) rendered: '{btn_txt}' {time_from_start:.3f}{RESET}")
  return button
  
def destroy_button(button):
  button.destroy()
  time = get_time()
  print(f"{TEXT_BLUE}Destroyed button: '{button}' {time:.3f}{RESET}")

def button_press(function, button):
  global current_screen
  if function == "loading":
    destroy_button(button)
    start_pixelquest()
  elif function == "test":
    test()
  elif function == "restart":
    destroy_button(button)
    time = get_time()
    print(f"{TEXT_RED}Exit button pressed: {time:.3f}{RESET}")
    remove_everything()
    close_screen()
    start()
  elif function == "menu":
    destroy_button(button)
    current_screen = "menu"
  elif function == "back_from_menu":
    current_screen = "game screen"
    destroy_button(button)
  play_audio_sfx("button1.mp3")
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Button press: {function} {time_from_start:.3f}{RESET}")

def button_colour(button):
  button.configure(bg="blue")

def add_label(label_txt):
  label = tk.Label(window, text = label_txt)
  label.pack()
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Label rendered: '{label_txt}' {time_from_start:.3f}{RESET}")
  return label

def destroy_label(label):
  label.destroy()
  time = get_time()
  print(f"{TEXT_BLUE}Destroyed label: '{label}' {time:.3f}{RESET}")

def add_textbox():
  global textbox_frame
  textbox_frame = tk.Frame()
  textbox_frame.pack()
  entry = tk.Entry(textbox_frame, width=10, font=("arial", 15))
  entry.pack(side="left")
  return entry

def textbox_submit():
  entry = add_textbox()
  submitted = tk.BooleanVar()
  def submit_pressed(btn, entry):
    global textbox_return_txt
    destroy_button(btn)
    textbox_return_txt = entry.get()
    destroy_textbox(entry)
    submitted.set(True)
  submit_btn = tk.Button(textbox_frame, text="Submit", command=lambda: submit_pressed(submit_btn, entry), bg="light blue", width=6, height=1, font=("arial",10))
  submit_btn.pack(pady=(0,10))
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_BLUE}Textbox rendered with submit button {time_from_start:.3f}{RESET}")
  window.wait_variable(submitted)
  return textbox_return_txt 

def destroy_textbox(textbox):
  textbox.destroy()
  time = get_time()
  print(f"{TEXT_BLUE}Destroyed textbox: '{textbox}' {time:.3f}{RESET}")

def add_canvas():
  global canvas
  canvas = tk.Canvas(window, width=screen_width, height=screen_height, bg="white")
  canvas.pack()
  time = get_time()
  print(f"{TEXT_BLUE}Added Canvas {screen_width}x{screen_height} {time:.3f}{RESET}")
  
def remove_everything():
  for item in window.winfo_children():
    item.destroy()
  time = get_time()
  print(f"{TEXT_BLUE}Removed everything {time:.3f}{RESET}")

def clear_canvas():
  canvas.delete("all")

def close_screen():
  window.destroy()
  now_time = t.time()
  time_from_start = now_time - start_time
  print(f"{TEXT_RED}Closed Tkinter window {time_from_start:.3f}{RESET}")

def get_time():
  import time as t
  time = t.time()
  time_from_start = time - start_time
  return time_from_start

#--------------------------------------------
#-----Audio----------------------------------
#--------------------------------------------

def play_audio_init():
  global audio_error
  audio_error = False
  try:
    pygame.mixer.init()
  except pygame.error:
    audio_error = True
    time = get_time()
    print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")
  time = get_time()
  print(f"{TEXT_BLUE}Initiated audio: {time:.3f}{RESET}")

def play_audio_load(filename):
  global audio_error
  if not audio_error:
    try:
        pygame.mixer.music.load(filename)
    except pygame.error:
      audio_error = True
      time = get_audio()
      print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")

def play_audio(filename):
  global audio_error
  if not audio_error:
    try:
      play_audio_load(filename)
      pygame.mixer.music.play(-1)
      time = get_time()
      print(f"{TEXT_BLUE}Playing audio: {filename} {time:.3f}{RESET}")
    except pygame.error:
      audio_error = True
      time = get_audio()
      print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")

def play_audio_sfx(filename):
  global audio_error
  if not audio_error:
    try:
      sound = pygame.mixer.Sound(filename)
      sound.play()
      time = get_time()
      print(f"{TEXT_BLUE}Playing sfx: {filename} {time:.3f}{RESET}")
    except pygame.error:
      audio_error = True
      time = get_audio()
      print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")

def play_audio_stop(filename):
  global audio_error
  if not audio_error:
    try: 
      pygame.mixer.music.stop()
      print(f"{TEXT_BLUE}Stopping audio: {filename} {time:.3f}{RESET}")
    except pygame.error:
      audio_error = True
      time = get_audio()
      print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")

def play_audio_pause(filename):
  global audio_error
  if not audio_error:
    try:
      pygame.mixer.music.pause()
      time = get_time()
      print(f"{TEXT_BLUE}Pausing audio: {filename} {time:.3f}{RESET}")
    except pygame.error:
      audio_error = True
      time = get_audio()
      print(f"{TEXT_RED}NO AUDIO: {time:.3f}{RESET}")

#--------------------------------------------
#-----Drawing--------------------------------
#--------------------------------------------

def draw_screen():
  def draw_screen_menu():
    button = draw_screen_button(30, 20, "Back", lambda: button_press("back_from_menu", button))
  def draw_screen_gamescreen():
    draw_screen_label(200, 20, f"x: {char_x}/{c_x:.3f} y: {char_y}/{c_y:.3f}")
    draw_sqr_complex(c_x, c_y, (c_x + tile_size_x), (c_y + tile_size_y), "blue")
    draw_screen_label(300, 20, f"{name}")
    draw_exit_button()
    button = draw_screen_button(screen_width - 30, 20, "Menu ☰", lambda: button_press("menu", button))
  if current_screen == "game screen":
    draw_screen_gamescreen()
  elif current_screen == "menu":
    draw_screen_menu()

def draw_screen_button(x, y, text, command):
  button = tk.Button(canvas, text=text, command=command)
  canvas.create_window(x, y, window=button)
  time = get_time()
  print(f"{TEXT_BLUE}Added screen_button: {text} {time:.3f}{RESET}")
  return button

def draw_screen_label(x, y, text):
  canvas.create_text(x, y, text=text)
  time = get_time()
  print(f"{TEXT_BLUE}Added screen_label: {text} {time:.3f}{RESET}")

def draw_exit_button():
  exit_button = draw_screen_button(50,20,"Exit ➡️", lambda: button_press("restart", exit_button))
  time = get_time()
  print(f"{TEXT_BLUE}Added exit button: {time:.3f}{RESET}")

def draw_sqr_complex(top_left_x, top_left_y, bottom_right_x, bottom_right_y, colour):
  if colour != None:
    canvas.create_rectangle(top_left_x, top_left_y, bottom_right_x, bottom_right_y, fill=colour)
  else:
    canvas.create_rectangle(top_left_x, top_left_y, bottom_right_x, bottom_right_y)
  time = get_time()
  print(f"{TEXT_BLUE}Added square complex: {time:.3f}{RESET}")

def draw_sqr(top_left_x, top_left_y, size, colour):
  bottom_right_x = top_left_x + size
  bottom_right_y = top_left_y + size
  if colour != None:
    canvas.create_rectangle(top_left_x, top_left_y, bottom_right_x, bottom_right_y, fill=colour)
  else:
    canvas.create_rectangle(top_left_x, top_left_y, bottom_right_x, bottom_right_y)
  time = get_time()
  print(f"{TEXT_BLUE}Added square: {time:.3f}{RESET}")

def draw_map():
  global mapname
  map_width = len(mapname[0])
  map_height = len(mapname)
  start_x = char_x - width
  start_y = char_y - height
  for y in mapname:
    for x in y:
      map_x = start_x + x
      map_y = start_y + y
      #Out of screen
      if map_x < 0 or map_x >= map_width or map_y < 0 or map_y >= map_height:
        draw_sqr(c_x, c_y, screen_resolution, "black")
      #Player
      elif map_x == char_x and map_y == char_y:
        draw_sqr(c_x, c_y, screen_resolution, "cyan")
      # Map
      elif mapname[map_y][map_x] == 0:
        draw_sqr(c_x, c_y, screen_resolution, "grey")
      elif mapname[map_y][map_x] == 1:
        draw_sqr(c_x, c_y, screen_resolution, "teal")
      elif mapname[map_y][map_x] == 2:
        draw_sqr(c_x, c_y, screen_resolution, "brown")
      elif mapname[map_y][map_x] == 3:
        draw_sqr(c_x, c_y, screen_resolution, "light green")
      elif mapname[map_y][map_x] == 4:
        draw_sqr(c_x, c_y, screen_resolution, "dark green")
      elif mapname[map_y][map_x] == 5:
        draw_sqr(c_x, c_y, screen_resolution, "dark grey")
      elif mapname[map_y][map_x] == 6:
        draw_sqr(c_x, c_y, screen_resolution, "grey")
      elif mapname[map_y][map_x] == 7:
        draw_sqr(c_x, c_y, screen_resolution, "light grey")
      elif mapname[map_y][map_x] == 8:
        draw_sqr(c_x, c_y, screen_resolution, "red")
      elif mapname[map_y][map_x] == 9:
        draw_sqr(c_x, c_y, screen_resolution, "gold")
      elif mapname[map_y][map_x] == 10:
        draw_sqr(c_x, c_y, screen_resolution, "green")
      elif mapname[map_y][map_x] == 11:
        draw_sqr(c_x, c_y, screen_resolution, "light blue")
      elif mapname[map_y][map_x] == 12:
        draw_sqr(c_x, c_y, screen_resolution, "dark brown")
      elif mapname[map_y][map_x] == 13:
        draw_sqr(c_x, c_y, screen_resolution, "dark blue")
      elif mapname[map_y][map_x] == 55:
        draw_sqr(c_x, c_y, screen_resolution, "black")
      elif mapname[map_y][map_x] == 33:
        draw_sqr(c_x, c_y, screen_resolution, "dark green")
      elif mapname[map_y][map_x] == 66:
        draw_sqr(c_x, c_y, screen_resolution, "grey")
      elif mapname[map_y][map_x] == 99:
        draw_sqr(c_x, c_y, screen_resolution, "red")
      elif mapname[map_y][map_x] == 14:
        draw_sqr(c_x, c_y, screen_resolution, "orange")
      elif mapname[map_y][map_x] == 222:
        draw_sqr(c_x, c_y, screen_resolution, "dark orange")
      elif mapname[map_y][map_x] == 15:
        draw_sqr(c_x, c_y, screen_resolution, "dark brown")
      elif mapname[map_y][map_x] == 151:
        draw_sqr(c_x, c_y, screen_resolution, "dark brown")
      elif mapname[map_y][map_x] == 152:
        draw_sqr(c_x, c_y, screen_resolution, "dark brown")
      elif mapname[map_y][map_x] == 153:
        draw_sqr(c_x, c_y, screen_resolution, "dark brown")
      #NPCs
      elif mapname[map_y][map_x] == 301:
        draw_sqr(c_x, c_y, screen_resolution, "blue")
      elif mapname[map_y][map_x] == 302:
        draw_sqr(c_x, c_y, screen_resolution, "blue")
      #special story blocks
      elif mapname[map_y][map_x] == 101:
        draw_sqr(c_x, c_y, screen_resolution, "grey")
      elif mapname[map_y][map_x] == 102:
        draw_sqr(c_x, c_y, screen_resolution, "light green") 
  
#--------------------------------------------
#-----Console--------------------------------
#--------------------------------------------

def generate_random(lower, upper):
  time = get_time()
  print(f"{TEXT_BLUE}Generated random number. {time:.3f}{RESET}")
  return r.randint(lower, upper)

#--------------------------------------------
#-----Key inputs-----------------------------
#--------------------------------------------

def key_inputs(event):
  global key
  key = event.keysym
  print(TEXT_BLUE + "User entered key: " + key + RESET)

def mouse_click(event):
  print(f"{TEXT_BLUE}User clicked mouse: ({event.x},{event.y}){RESET}")
  
#--------------------------------------------
#-----Game variables-------------------------
#--------------------------------------------

def init_game_var():
  global name, hp, mp, max_hp, max_mp, lvl, x, y, c_x, c_y, cam_x, cam_y, is_gameloop, key, screen_x1, screen_x2, screen_y1, screen_y2, mapname, tile_size_x, tile_size_y, current_screen, char_x, char_y, width, height, screen_resolution, audio_error

  current_screen = "game screen"
  screen_x1 = 30
  screen_y1 = 30
  screen_x2 = screen_width - 30
  screen_y2 = screen_height - 30

  screen_resolution = 30 #How many tiles per screen
  
  width = 30
  height = 30
  
  tile_size_x = (screen_x2 - screen_x1)/screen_resolution
  tile_size_y = (screen_y2 - screen_y1)/screen_resolution

  name = ""
  hp = 0
  mp = 0
  max_hp = 0
  max_mp = 0
  lvl = 0
  c_x = 0
  c_y = 0

  char_x = 0
  char_y = 0

  is_gameloop = False
  key = ""
  mapname = ramu_castle_map

  audio_error = False

def maps():
  global ramu_castle_map, ramu_castle_map_floor_2, world_map, ladar, ladar_floor_1, ladar_floor_2, twilight_town
  #all maps are rectangles so map_width = len(mapname[0]).
  ramu_castle_map = [
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,5,5,5,5,5,5,5,6,6,5,5,5,5,6,6,5,5,5,5,5,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,5,5,5,6,6,5,5,5,6,6,5,5,6,6,5,5,5,6,6,5,5,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,5,5,6,6,6,5,5,5,5,5,5,5,5,5,5,6,6,6,5,5,3,3,3,3,3,3,3,4,3,3,3],
    [3,3,3,3,3,3,3,3,3,5,6,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,6,5,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,5,6,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,6,5,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,5,5,5,5,5,5,5,5,5,5,2,2,5,5,5,5,5,5,5,5,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,4,3,3,3,3,3,3,3,3,3,3],
    [3,4,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,12,12,12,12,3,3,3,3,3,3,3,3,3,3,3,3,3,4,3,3,3,3],
  ]

  ramu_castle_map_floor_2 = [
    [7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,9,9,9,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,9,8,9,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,9,8,9,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,10,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,8,8,8,8,8,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,8,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,8,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,7],
    [7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7],
  ]
  
  world_map = [
    [ 1,  1, 11, 13, 11, 13, 11, 11, 13, 11, 1 , 13, 13, 13,   1, 13, 11, 11, 13,  1, 13, 11],
    [ 1, 11,  1, 11, 13, 13, 13, 11,  1,  1, 11, 13,  1, 11,  13,  1,  1, 13, 13, 11,  1, 13],
    [11, 13,  5,  5,  5,  5,  5,  5,  5, 11, 13, 13, 13,  1,   5,  5,  1,  1, 11, 13, 11, 11],
    [13,  5,  5,  3,  3,  3,  3,  3,  5,  5,  5,  5,  5,  5,   3,  3,  5,  5,  1, 11, 11,  1],
    [ 1,  5,  3,  2,  3,  3,  3,  3,  3,  4,  3,  3,  3,  3,   3,  3,  4,  5,  1,  1, 13, 13],
    [13,  1,  5,  3,  3,  3,  3,  3,  4,  3,  3,  3,  4, 12,   4,  3,  3,  3,  5,  1, 11, 13],
    [13,  5,  3,  3,  4,  3,  4,  3,  3,  3,  3,  3,  4,  4,   3,  3,  3,  4,  3,  5,  1, 11],
    [13, 11,  5,  3,  3,  3,  3,  3,  3,  3,  5,  5,  5,  5,   3,  3,  3,  4,  3,  5, 13,  1],
    [13, 13,  5,  3,  3,  3,  3,  3,  3,  5, 11, 13, 13, 11,   5,  3,  3,  3,  3,  3,  5, 11],
    [13, 11,  5,  3,  3,  3,  4,  3,  4,  5, 11,  1,  1, 11,   5,  3,  3,  4,  3,  5,  1,  1],
    [13,  5,  4,  3,  3,  3,  3,  3,  3,  3,  5,  5,  5,  5,   3,  3,  3,  3, 14,  5,  1, 13],
    [ 1,  1,  5,  3,  3,  4,  3,  3,  3,  3,  3,  3,  3,  3,   3,  3,222, 14,  5, 13,  1, 11],
    [ 1,  1, 11,  5,  3,  3,  5,  5,  3,  3,  3,  4,  3,  3,  14, 14, 14, 14,  5, 11,  1, 11],
    [ 1, 11,  1, 11,  5,  5, 13,  5,  5,  4,  5,  3,  3, 14,  14,  5,  5,  5, 11, 13, 13,  1],
    [ 1,  1, 11, 13, 11, 13, 11, 11,  5,102,  5,  5,  5,  5,  13,  1, 13, 13, 11,  1, 11,  1],
    [ 1,  1, 11, 13, 11, 13, 11, 11,  5,101,  5, 13, 13, 13,   1, 13, 11, 11, 13,  1, 13, 11],
    [ 1, 11,  1, 11, 13, 13, 13, 11,  1,  1, 11, 13,  1, 11,  13,  1,  1, 13, 13, 11,  1, 13],
  ]
  
  ladar = [
    [6,6,6,5,6,6,4,3,3,4,3,4,33],
    [6,5,6,6,6,6,4,4,3,3,3,3,33],
    [6,6,6,6,6,6,4,3,3,4,3,4,33],
    [5,6,6,5,6,12,3,3,3,3,4,3,33],
    [6,6,6,6,12,12,3,3,3,3,3,4,33],
    [4,3,3,3,3,4,3,3,3,3,3,3,33],
    [3,4,3,3,3,3,3,3,3,3,3,3,33],
    [33,33,33,33,33,33,33,33,33,33,33,33,33],
  ]
  
  ladar_floor_1 = [
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [6,7,7,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,6],
    [6,7,12,7,7,7,6,6,7,6,7,7,7,7,7,7,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,7,6,6,6,6,6,6,6,7,6],
    [6,6,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,7,7,7,7,7,7,7,7,7,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,6,6,6,6,6,6,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,6,7,6],
    [6,7,6,7,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,6,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,6,6,7,6],
    [6,7,6,6,7,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,7,6],
    [6,7,6,6,7,6,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,7,7,7,7,7,6,7,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,7,6],
    [6,7,6,6,7,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,6,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,7,6],
    [6,7,6,6,6,7,6,6,7,6,7,7,7,7,7,7,6,7,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,6,7,6,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,6,7,6,7,7,7,7,7,7,6,6,6,6,6,6,6,6,6,7,6,7,6,6,6,6,6,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,7,6,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,7,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,7,6,7,6,7,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,7,6,7,6,7,7,7,7,7,7,7,7,6,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,6,6,6,6,6,7,6,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,7,7,7,7,6,7,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,7,7,7,7,6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,7,7,7,7,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,7,6,6,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,6,7,6,7,7,7,7,7,7,7,7,7,6,7,6],
    [6,7,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,7,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,2,6],
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
  ]
  
  ladar_floor_2 = [
    [6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,99,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,6],
    [6,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,7,2,6],
    [6,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66,66],
  ]
  
  twilight_town = [
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,15,15,15,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,153,15,302,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,15,15,15,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,15,15,15,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,151,152,301,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,15,15,15,15,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
    [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],
  ]

  time = get_time()
  print(f"{TEXT_YELLOW}Loaded Maps: {time}{RESET}")

def update_variables():
  global c_x, c_y, key
  if key == None:
    return
  else:
    if key != "":
      if key == "w":
        c_y -= tile_size_y
      if key == "a":
        c_x -= tile_size_x
      if key == "s":
        c_y += tile_size_y
      if key == "d":
        c_x += tile_size_x
      key = ""

  view = []

  char_x = c_x / width
  char_y = c_y / height

#--------------------------------------------
#-----PixelQuest start-----------------------
#--------------------------------------------

def start_pixelquest():
  global name, is_gameloop
  label2 = add_label("")
  label3 = add_label("")
  label = add_label("Enter your character's name:")
  name = textbox_submit()
  label1 = add_label(name)
  label4 = add_label("Saving name...")
  t.sleep(3)
  maps()
  remove_everything()
  add_canvas()
  is_gameloop = True
  draw_exit_button()
  draw_screen()
  gameloop()

#--------------------------------------------
#-----Gameloop-------------------------------
#--------------------------------------------

def gameloop():
  if is_gameloop:
    update_variables()
    clear_canvas()
    draw_screen()
    draw_map()
    window.after(200, gameloop)
  
#--------------------------------------------
#-----Loading screen-------------------------
#--------------------------------------------

def start():
  load_tkinter()
  maps()
  init_game_var()
  print(f"{TEXT_YELLOW}Screen dimentions: {screen_width}x{screen_height}{RESET}")
  label = add_label(f"PixelQuest {version}")
  window.bind("<KeyPress>", key_inputs)
  window.bind("<Button-1>", mouse_click)
  button = add_button("Press here", lambda: button_press("loading", button))
  window.mainloop()

#--------------------------------------------
#-----Code execution-------------------------
#--------------------------------------------

start()







