import tkinter
from tkinter import*
import random
from tkinter import messagebox
from tkinter import ttk
import winsound
import pygame
import time
import sqlite3

pygame.init()
pygame.mixer.init()
pygame.mixer.music.load("elevate-20240427-spok.mp3")
button_sound = pygame.mixer.Sound("multyashnyiy-zvuk-najatiya-na-knopku-30362.mp3")

button_select = pygame.mixer.Sound("WOT BUUTON SELECT SOUND.mp3")

game_count_sound = pygame.mixer.Sound("WOT count SOUND.mp3")

game_go_sound = pygame.mixer.Sound("WOT GO! SOUND.mp3")

pygame.mixer.music.play(-1)

database = sqlite3.connect("WOT_DataBase.db")
database_asistent = database.cursor()
database_asistent.execute("CREATE TABLE IF NOT EXISTS GameSettings(id INTEGER PRIMARY KEY,GameInformator TEXT NOT NULL)")

main_root = Tk()
main_root.title("War of Technologies")
main_root.iconbitmap(r"WOT Logo.ico")
main_root.geometry("700x450")
main_root_canvas = Canvas(main_root, width = 700, height = 450, bg = "white")
main_root_canvas.place(relx = .5, rely = .5, anchor = CENTER)

main_root_bg_image = PhotoImage(file = "WOT main menu bg.png")

main_menu_bg2_image = PhotoImage(file = "WOT BG MENU.png")

settings_bg_image = PhotoImage(file = "WOT settings bg.png")

test_card = PhotoImage(file = "WOT карты 8 system.png")

test_card2 = PhotoImage(file = "WOT карты 8 system1.png")

directory_bg_image = PhotoImage(file = "FINAL direct bg.png")

directory_table_image = PhotoImage(file = "WOT Table 1.png")

game_table_image = PhotoImage(file = "WOT GamePlay table.png")

game_blue_colode = PhotoImage(file = "WOT card blue colode.png")

game_red_colode = PhotoImage(file = "WOT card red colode.png")

card_n2b = PhotoImage(file = "WOT n2 b.png")
card_n2r = PhotoImage(file = "WOT n2 r.png")
card_n4b = PhotoImage(file = "WOT n4 b.png")
card_n4r = PhotoImage(file = "WOT n4 r.png")
card_n6b = PhotoImage(file = "WOT n6 b.png")
card_n6r = PhotoImage(file = "WOT n6 r.png")
card_n8b = PhotoImage(file = "WOT n8 b.png")
card_n8r = PhotoImage(file = "WOT n8 r.png")
card_n10b = PhotoImage(file = "WOT n10 b.png")
card_n10r = PhotoImage(file = "WOT n10 r.png")

card_s2b = PhotoImage(file = "WOT s2 b.png")
card_s2r = PhotoImage(file = "WOT s2 r.png")
card_s4b = PhotoImage(file = "WOT s4 b.png")
card_s4r = PhotoImage(file = "WOT s4 r.png")
card_s6b = PhotoImage(file = "WOT s6 b.png")
card_s6r = PhotoImage(file = "WOT s6 r.png")
card_s8b = PhotoImage(file = "WOT s8 b.png")
card_s8r = PhotoImage(file = "WOT s8 r.png")
card_s10b = PhotoImage(file = "WOT s10 b.png")
card_s10r = PhotoImage(file = "WOT s10 r.png")


card_n2b_game_image = PhotoImage(file = "WOT game n2 b(1).png")
card_n2r_game_image = PhotoImage(file = "WOT game n2 r(1).png")
card_n4b_game_image = PhotoImage(file = "WOT game n4 b(1).png")
card_n4r_game_image = PhotoImage(file = "WOT game n4 r(1).png")
card_n6b_game_image = PhotoImage(file = "WOT game n6 b(1).png")
card_n6r_game_image = PhotoImage(file = "WOT game n6 r(1).png")
card_n8b_game_image = PhotoImage(file = "WOT game n8 b.png")
card_n8r_game_image = PhotoImage(file = "WOT game n8 r.png")
card_n10b_game_image = PhotoImage(file = "WOT game n10 b.png")
card_n10r_game_image = PhotoImage(file = "WOT game n10 r.png")

card_s2b_game_image = PhotoImage(file = "WOT game s2 b.png")
card_s2r_game_image = PhotoImage(file = "WOT game s2 r.png")
card_s4b_game_image = PhotoImage(file = "WOT game s4 b.png")
card_s4r_game_image = PhotoImage(file = "WOT game s4 r.png")
card_s6b_game_image = PhotoImage(file = "WOT game s6 b.png")
card_s6r_game_image = PhotoImage(file = "WOT game s6 r.png")
card_s8b_game_image = PhotoImage(file = "WOT game s8 b.png")
card_s8r_game_image = PhotoImage(file = "WOT game s8 r.png")
card_s10b_game_image = PhotoImage(file = "WOT game s10 b.png")
card_s10r_game_image = PhotoImage(file = "WOT game s10 r.png")

red_oponent_card = PhotoImage(file = "WOT game red back card.png")


game_counter_1 = PhotoImage(file = "WOT game count 1.png")
game_counter_2 = PhotoImage(file = "WOT ggame count 2.png")
game_counter_3 = PhotoImage(file = "WOT game count 3.png")

game_counter_GO = PhotoImage(file = "WOT game count GO!.png")

white_bg = PhotoImage(file = "WOT white bg.png")
black_bg = PhotoImage(file = "WOT black bg.png")
red_bg = PhotoImage(file = "WOT red bg.png")

info_n2b_image = PhotoImage(file = "WOT info n2b.png")
info_n4b_image = PhotoImage(file = "WOT info n4b.png")
info_n6b_image = PhotoImage(file = "WOT info n6b.png")
info_n8b_image = PhotoImage(file = "WOT info n8b.png")
info_n10b_image = PhotoImage(file = "WOT info n10b.png")
info_s2b_image = PhotoImage(file = "WOT info s2b.png")
info_s4b_image = PhotoImage(file = "WOT info s4b.png")
info_s6b_image = PhotoImage(file = "WOT info s6b.png")
info_s8b_image = PhotoImage(file = "WOT info s8b.png")
info_s10b_image = PhotoImage(file = "WOT info s10b.png")
info_n2r_image = PhotoImage(file = "WOT info n2r.png")
info_n4r_image = PhotoImage(file = "WOT info n4r.png")
info_n6r_image = PhotoImage(file = "WOT info n6r.png")
info_n8r_image = PhotoImage(file = "WOT info n8r.png")
info_n10r_image = PhotoImage(file = "WOT info n10r.png")
info_s2r_image = PhotoImage(file = "WOT info s2r.png")
info_s4r_image = PhotoImage(file = "WOT info s4r.png")
info_s6r_image = PhotoImage(file = "WOT info s6r.png")
info_s8r_image = PhotoImage(file = "WOT info s8r.png")
info_s10r_image = PhotoImage(file = "WOT info s10r.png")


game_blue_turn_image = PhotoImage(file = "WOT game blue turn.png")
game_red_turn_image = PhotoImage(file = "WOT game red turn.png")

game_table_image_card_n2b = PhotoImage(file = "WOT game table n2 b.png")
game_table_image_card_n2r = PhotoImage(file = "WOT game table n2 r.png")
game_table_image_card_n4b = PhotoImage(file = "WOT game table n4b.png")
game_table_image_card_n4r = PhotoImage(file = "WOT game table n4 r.png")
game_table_image_card_n6b = PhotoImage(file = "WOT game table n6 b.png")
game_table_image_card_n6r = PhotoImage(file = "WOT game table n6 r.png")
game_table_image_card_n8b = PhotoImage(file = "WOT game table n8 b.png")
game_table_image_card_n8r = PhotoImage(file = "WOT game table n8 r.png")
game_table_image_card_n10b = PhotoImage(file = "WOT game table n10b.png")
game_table_image_card_n10r = PhotoImage(file = "WOT game table n10r.png")

game_table_image_card_s2b = PhotoImage(file = "WOT game table s2b.png")
game_table_image_card_s2r = PhotoImage(file = "WOT game table s2r.png")
game_table_image_card_s4b = PhotoImage(file = "WOT game table s4 b.png")
game_table_image_card_s4r = PhotoImage(file = "WOT  game table s4 r.png")
game_table_image_card_s6b = PhotoImage(file = "WOT game table s6 b.png")
game_table_image_card_s6r = PhotoImage(file = "WOT game table s6r.png")
game_table_image_card_s8b = PhotoImage(file = "WOT game table s8 b.png")
game_table_image_card_s8r = PhotoImage(file = "WOT game table s8r.png")
game_table_image_card_s10b = PhotoImage(file = "WOT game table s10b.png")
game_table_image_card_s10r = PhotoImage(file = "WOT game table s10r.png")

game_gray_bg = PhotoImage(file = "WOT gray blind bg.png")

game_ready_image = PhotoImage(file = "WOT ready button.png")

game_win_image = PhotoImage(file = "WOT game win.png")
game_lose_image = PhotoImage(file = "WOT game lose.png")

game_next_turn_image = PhotoImage(file = "WOT next turn.png")

game_rules_1  =PhotoImage(file = "WOT game rules 1.png")
game_rules_2  =PhotoImage(file = "WOT game rules 2.png")
game_rules_3  =PhotoImage(file = "WOT game rules 3.png")
game_rules_4  =PhotoImage(file = "WOT game rules 4.png")
game_rules_5  =PhotoImage(file = "WOT game rules 5.png")
game_rules_6  =PhotoImage(file = "WOT game rules 6.png")
game_rules_7  =PhotoImage(file = "WOT game rules 7.png")
game_rules_8  =PhotoImage(file = "WOT game rules 8.png")
game_rules_9  =PhotoImage(file = "WOT game rules 9.png")

game_rules_massive = [game_rules_1, game_rules_2, game_rules_3, game_rules_4, game_rules_5, game_rules_6, game_rules_7,
                      game_rules_8, game_rules_9]

card_parametr1 = [card_n2b, card_n4b, card_n6b, card_n8b, card_n10b, card_s2b,
                  card_s4b, card_s6b, card_s8b, card_s10b,card_n2r, card_n4r,
                  card_n6r, card_n8r, card_n10r,card_s2r,card_s4r, card_s6r,
                  card_s8r, card_s10r]

card_parametr2 = [card_n2b, card_n4b, card_n6b, card_n8b, card_n10b,card_n2r,
                  card_n4r, card_n6r, card_n8r, card_n10r, card_s2b, card_s4b,
                  card_s6b, card_s8b, card_s10b, card_s2r, card_s4r, card_s6r,
                  card_s8r, card_s10r]

card_parametr3 = [card_n2b, card_s2b, card_n2r, card_s2r, card_n4b, card_s4b,
                  card_n4r, card_s4r, card_n6b, card_s6b, card_n6r, card_s6r,
                  card_n8b,card_s8b, card_n8r, card_s8r, card_n10b, card_s10b,
                  card_n10r, card_s10r]

game_blue_colode_massive_images = [card_n2b_game_image, card_n2b_game_image, card_n4b_game_image, card_n4b_game_image, card_n6b_game_image, card_n6b_game_image, card_n8b_game_image, card_n8b_game_image, card_n10b_game_image,
                            card_s2b_game_image, card_s2b_game_image, card_s4b_game_image, card_s4b_game_image, card_s6b_game_image, card_s6b_game_image, card_s8b_game_image, card_s8b_game_image, card_s10b_game_image]

game_red_colode_massive_images = [card_n2r_game_image, card_n2r_game_image, card_n4r_game_image, card_n4r_game_image, card_n6r_game_image, card_n6r_game_image, card_n8r_game_image, card_n8r_game_image, card_n10r_game_image,
                            card_s2r_game_image, card_s2r_game_image, card_s4r_game_image, card_s4r_game_image, card_s6r_game_image, card_s6r_game_image, card_s8r_game_image, card_s8r_game_image, card_s10r_game_image]


blue_net_inventory_images = [card_n2b_game_image, card_n4b_game_image, card_n6b_game_image, card_n8b_game_image, card_n10b_game_image] # -1 -lvl/2
blue_system_inventory_images = [card_s2b_game_image, card_s4b_game_image, card_s6b_game_image, card_s8b_game_image, card_s10b_game_image]

red_net_inventory_images = [game_table_image_card_n2r, game_table_image_card_n4r, game_table_image_card_n6r, game_table_image_card_n8r, game_table_image_card_n10r] # -1 -lvl/2
red_system_inventory_images = [game_table_image_card_s2r, game_table_image_card_s4r, game_table_image_card_s6r, game_table_image_card_s8r, game_table_image_card_s10r]

game_blue_net_table_cards_images = [game_table_image_card_n2b,game_table_image_card_n4b,game_table_image_card_n6b,game_table_image_card_n8b,game_table_image_card_n10b]
game_blue_sys_table_cards_images = [game_table_image_card_s2b,game_table_image_card_s4b,game_table_image_card_s6b,game_table_image_card_s8b,game_table_image_card_s10b]

game_blue_inventory_lvl = []

game_blue_inventory_mast = []

card_n2b_game = 0
card_n2r_game = 0
card_n4b_game = 0
card_n4r_game = 0
card_n6b_game = 0
card_n6r_game = 0
card_n8b_game = 0
card_n8r_game = 0
card_n10b_game = 0
card_n10r_game = 0

card_s2b_game = 0
card_s2r_game = 0
card_s4b_game = 0
card_s4r_game = 0
card_s6b_game = 0
card_s6r_game = 0
card_s8b_game = 0
card_s8r_game = 0
card_s10b_game = 0
card_s10r_game = 0

game_blue_colode_massive_create = [card_n2b_game, card_n2b_game, card_n4b_game, card_n4b_game, card_n6b_game, card_n6b_game, card_n8b_game, card_n8b_game, card_n10b_game,
                            card_s2b_game, card_s2b_game, card_s4b_game, card_s4b_game, card_s6b_game, card_s6b_game, card_s8b_game, card_s8b_game, card_s10b_game]

game_red_colode_massive_create = [card_n2r_game, card_n2r_game, card_n4r_game, card_n4r_game, card_n6r_game, card_n6r_game, card_n8r_game, card_n8r_game, card_n10r_game,
                            card_s2r_game, card_s2r_game, card_s4r_game, card_s4r_game, card_s6r_game, card_s6r_game, card_s8r_game, card_s8r_game, card_s10r_game]

funct_count1 = 0
funct_count2 = 0
funct_count3 = 0
funct_count4 = 0
funct_count5 = 0
funct_count6 = 0
funct_count7 = 0
funct_count8 = 0
funct_count9 = 0
funct_count10 = 0
funct_count11 = 0
funct_count12 = 0
funct_count13 = 0
funct_count14 = 0
funct_count15 = 0
funct_count16 = 0
funct_count17 = 0
funct_count18 = 0
funct_count19 = 0
funct_count20 = 0

card_funct_count_parametr1 = [funct_count1, funct_count1, funct_count1, funct_count1, funct_count1, funct_count1, funct_count1,
                             funct_count1, funct_count1, funct_count1, funct_count1, funct_count1, funct_count1, funct_count1,
                             funct_count1, funct_count1, funct_count1, funct_count1, funct_count1, funct_count1]

slider_card1 = 0
slider_card2 = 0
slider_card3 = 0
slider_card4 = 0
slider_card5 = 0
slider_card6 = 0
slider_card7 = 0
slider_card8 = 0
slider_card9 = 0
slider_card10 = 0
slider_card11 = 0
slider_card12 = 0
slider_card13 = 0
slider_card14 = 0
slider_card15 = 0
slider_card16 = 0
slider_card17 = 0
slider_card18 = 0
slider_card19 = 0
slider_card20 = 0

slider_card_massive = [slider_card1, slider_card2, slider_card3, slider_card4, slider_card5, slider_card6, slider_card7, slider_card8,
                       slider_card9, slider_card10, slider_card11, slider_card12, slider_card13, slider_card14, slider_card15, slider_card16,
                       slider_card17, slider_card18, slider_card19, slider_card20]


directory_canvas_count = 0

count_back_3_counter = 0
count_back_2_counter = 0
count_back_1_counter = 0
count_back_GO_counter = 0
count_back_GO_cleaner_counter = 0

start_time_count = 0

filtr_parametr = "По цвету"

filtr_input_get = StringVar()

main_root_logo_x = 440
main_root_logo_y = 170

main_root_bg_x = 302
main_root_bg_y = 175

main_root_bg2_x = 350
main_root_bg2_y = 210

main_root_name_x = 160
main_root_name_y = 95

settings_bg_x = 352
settings_bg_y = 228

global game_blue_choosed_lvl_cards_2
global game_blue_choosed_mast_cards_2
game_blue_choosed_lvl_cards_2 = []
game_blue_choosed_mast_cards_2 = []

global game_blue_choosed_lvl_cards_1
global game_blue_choosed_mast_cards_1
game_blue_choosed_lvl_cards_1 = []
game_blue_choosed_mast_cards_1 = []

global blue_card_lvls_sum1
global blue_card_lvls_sum2

blue_card_lvls_sum1 = 0
blue_card_lvls_sum2 = 0

global game_round_resoults_counter
game_round_resoults_counter = 0

settings_gameplay_massive = ["Вкл", "Выкл"]

directory_combobox_massive = ["По цвету", "По масти","По уровню"]

main_root_canvas.create_image(main_root_bg_x, main_root_bg_y, image = main_root_bg_image)

main_root_canvas.create_image(main_root_bg2_x,main_root_bg2_y, image = main_menu_bg2_image)

settings_canvas = Canvas(main_root, width = 700, height = 450)

settings_canvas.create_image(settings_bg_x, settings_bg_y, image = settings_bg_image)

music_settings_label = ttk.Label(main_root, text = "Аудио:", font = "Arial, 34")

gameplay_settings_label = ttk.Label(main_root, text = "Геймплей:", font = "Arial, 33")

gameplay_settings_label2 = ttk.Label(main_root, text = "Информатор:", font = "Arial, 25")
gameplay_settings_label3 = ttk.Label(main_root, text = "Доп. информация о картах", font = "Arial, 17")

music_settings_label2 = ttk.Label(main_root, text = "Музыка:", font = "Arial, 22")
music_settings_label3 = ttk.Label(main_root, text = "Фоновая музыка", font = "Arial, 17")

effects_settings_label = ttk.Label(main_root, text = "Эффекты:", font = "Arial, 24")
effects_settings_label2 = ttk.Label(main_root, text = "Звуки взаимодействия с интерфейсом", font = "Arial, 17")

gameplay_settings_box = ttk.Combobox(main_root, values = settings_gameplay_massive, width = 11)

def set_volume_music(val):
    volume_music = float(val)
    pygame.mixer.music.set_volume(volume_music)

def set_volume_effects(eff):
    volume_effects = float(eff)
    pygame.mixer.Sound.set_volume(button_sound, volume_effects)

    pygame.mixer.Sound.set_volume(button_select, volume_effects)


settings_music_slider = ttk.Scale(main_root, from_ = 0, to = 1, orient="horizontal", length = 380, command = set_volume_music)
settings_music_slider.set(0.5)
settings_effect_slider = ttk.Scale(main_root, from_ = 0, to = 1, orient="horizontal", length = 380, command = set_volume_effects)
settings_effect_slider.set(0.5)

def settings_close():

    button_sound.play()

    settings_canvas.place(relx = 10, rely =10, anchor = CENTER)

    play_button.place(relx=.495, rely=.54, anchor=CENTER)

    settings_button.place(relx=.495, rely=.63, anchor=CENTER)

    directory_button.place(relx=.495, rely=.72, anchor=CENTER)

    exite_button.place(relx=.495, rely=.81, anchor=CENTER)

    exite_settings_button.place(relx=10, rely=10, anchor=CENTER)

    reset_settings_button.place(relx = 10, rely = 10, anchor = CENTER)

    music_settings_label.place(relx=10, rely=10, anchor=CENTER)

    music_settings_label2.place(relx=10, rely=10, anchor=CENTER)
    music_settings_label3.place(relx=10, rely=10, anchor=CENTER)

    effects_settings_label.place(relx=10, rely=10, anchor=CENTER)
    effects_settings_label2.place(relx=10, rely=10, anchor=CENTER)

    settings_music_slider.place(relx=10, rely=.3, anchor=CENTER)

    settings_effect_slider.place(relx=10, rely=.3, anchor=CENTER)

    gameplay_settings_label.place(relx=10, rely=.7, anchor=CENTER)

    gameplay_settings_label2.place(relx = 10, rely = .8, anchor = CENTER)

    gameplay_settings_label3.place(relx = 10, rely = .938, anchor = CENTER)

    gameplay_settings_box.place(relx = 10, rely = .855, anchor = CENTER)

def reset_settings():
    settings_music_slider.set(0.5)
    settings_effect_slider.set(0.5)

exite_settings_button = ttk.Button(main_root, text = "🠈 Назад   ", width = 24, command = settings_close)
reset_settings_button = ttk.Button(main_root, text = "Сбросить", width = 24, command = reset_settings)

def settings_open():

    button_sound.play()

    settings_canvas.place(relx = .5, rely =.5, anchor = CENTER)

    play_button.place(relx = 10, rely = 10, anchor = CENTER)

    settings_button.place(relx=10, rely=10, anchor=CENTER)

    directory_button.place(relx=10, rely=10, anchor=CENTER)

    exite_button.place(relx=10, rely=10, anchor=CENTER)

    exite_settings_button.place(relx = .15, rely = .057, anchor = CENTER)

    reset_settings_button.place(relx=.85, rely=.057, anchor=CENTER)

    music_settings_label.place(relx = .15, rely = .21, anchor = CENTER)

    music_settings_label2.place(relx=.132, rely=.34, anchor=CENTER)
    music_settings_label3.place(relx=.178, rely=.42, anchor=CENTER)

    effects_settings_label.place(relx=.158, rely=.53, anchor=CENTER)
    effects_settings_label2.place(relx=.348, rely=.62, anchor=CENTER)

    settings_music_slider.place(relx=.5, rely=.35, anchor=CENTER)

    settings_effect_slider.place(relx=.55, rely=.54, anchor=CENTER)

    gameplay_settings_label.place(relx = .195, rely = .73, anchor = CENTER)

    gameplay_settings_label2.place(relx = .19, rely = .85, anchor = CENTER)

    gameplay_settings_label3.place(relx = .25, rely = .938, anchor = CENTER)

    gameplay_settings_box.place(relx = .41, rely = .855, anchor = CENTER)

    gameplay_settings_box.delete(0, END)

    gameplay_settings_box.insert(0, "Выкл")

def game_open():
    global start_time_count
    global game_blue_inventory_lvl
    game_blue_inventory_lvl = []

    global game_blue_inventory_mast
    game_blue_inventory_mast = []

    global game_red_inventory_lvl
    game_red_inventory_lvl = []

    global game_red_inventory_mast
    game_red_inventory_mast = []

    blue_random_card_lvl_generating = [2, 2, 4, 4, 6, 6, 8, 8, 10]

    red_random_card_lvl_generating = [2, 2, 4, 4, 6, 6, 8, 8, 10]

    for i in range(5):
        random_blue_card_lvl = random.randint(0, len(red_random_card_lvl_generating)-1)
        random_blue_card_mast = random.randint(1,2)

        random_red_card_lvl = random.randint(0, len(red_random_card_lvl_generating)-1)
        random_red_card_mast = random.randint(1,2)

        game_blue_inventory_lvl.append(blue_random_card_lvl_generating[random_blue_card_lvl])
        blue_random_card_lvl_generating.pop(random_blue_card_lvl)

        game_blue_inventory_mast.append(random_blue_card_mast)

        game_red_inventory_lvl.append(red_random_card_lvl_generating[random_red_card_lvl])
        red_random_card_lvl_generating.pop(random_red_card_lvl)

        game_red_inventory_mast.append(random_red_card_mast)

    button_sound.play()

    game_root = tkinter.Toplevel()
    game_root.title("Game")
    game_root.iconbitmap(r"WOT Logo.ico")
    game_root.geometry("1200x800")

    game_canvas = Canvas(game_root, width = 1200, height = 800, bg = "white")
    game_canvas.place(relx = .5, rely = .5, anchor = CENTER)


    def blue_card_getting(event):
        button_sound.play()
        print("Синяя карта")

    def red_card_getting(event):
        button_sound.play()
        print("Красная карта")


    game_canvas.create_image(605, 405, image = game_table_image)

    blue_colode = game_canvas.create_image(150, 400, image = game_blue_colode)
    game_canvas.tag_bind(blue_colode, "<Button-1>", blue_card_getting)

    red_colode = game_canvas.create_image(1060, 400, image = game_red_colode)
    game_canvas.tag_bind(red_colode, "<Button-1>", red_card_getting)

    game_check_card_button = ttk.Button(game_root, text = "Осмотреть", width = 25)
    game_use_card_button = ttk.Button(game_root, text="Использовать", width = 25)
    game_stop_card_button = ttk.Button(game_root, text="Отмена", width=25)

    def cards_display():
        cords_blue_place_massive_x = [300,900,450,750,600]
        cords_blue_place_massive_y = [810,810,790,790,760]

        cords_red_place_massive_x = [300,900,450,750,600]
        cords_red_place_massive_y = [-80,-80,-50,-50,-30]

        card1 = 0
        card2 = 0
        card3 = 0
        card4 = 0
        card5 = 0

        global card_numbers_massive
        card_numbers_massive = [card1, card2, card3, card4, card5]


        global game_inventory_red_cards_images

        game_inventory_red_cards_images = []

        global game_inventory_blue_cards_images

        game_inventory_blue_cards_images = []

        image_index_swap = 0
        mast_swap = 0
        game_table_mast_swap = 0
        mast_swap2 = 0

        seen_mast_swap = 0
        seen_image_index_swap = 0

        blue_card_table_massive_lvl = []
        blue_card_table_massive_mast = []

        global blue_card_index_deleting
        blue_card_index_deleting = []

        global game_blue_cards_on_table_deleting
        game_blue_cards_on_table_deleting = []

        global game_blue_cards_names_del
        game_blue_cards_names_del = 0

        global card_del_index
        card_del_index = -1

        global card_move_chooser
        def card_move_chooser(card_number):

            print(f"Номер карты после хода: {card_number}")

            if game_blue_inventory_mast[card_number] == 1:
                seen_mast_swap = blue_net_inventory_images

            elif game_blue_inventory_mast[card_number] == 2:
                seen_mast_swap = blue_system_inventory_images

            seen_image_index_swap = game_blue_inventory_lvl[card_number] - (game_blue_inventory_lvl[card_number] // 2 + 1)

            global game_inventory_red_cards_images
            gray_bg = game_canvas.create_image(600,400, image = game_gray_bg)
            seen_card = game_canvas.create_image(600, 350, image = seen_mast_swap[seen_image_index_swap])

            def game_card_use():
                global game_blue_turn_start_count
                global game_table_red_cards_mast
                global game_table_red_cards_lvl
                global game_blue_choosed_mast_cards_1
                global game_blue_choosed_lvl_cards_2
                global game_blue_choosed_mast_cards_2
                global card_del_index

                print(game_blue_turn_start_count)

                print(f"Список уровней карт: {game_blue_inventory_lvl}")
                print(f"Список мастей карт: {game_blue_inventory_mast}")

                if game_blue_turn_start_count == 1:
                    if len(game_blue_choosed_lvl_cards_1 + game_blue_choosed_lvl_cards_2) <= 3:
                        if len(game_table_red_cards_mast) == 2:
                            global blue_card_lvls_sum1
                            global blue_card_lvls_sum2

                            if len(game_blue_choosed_lvl_cards_1) < 2 and blue_card_lvls_sum1 < game_table_red_cards_lvl[0]:
                                print(game_blue_choosed_lvl_cards_1)
                                print(game_blue_choosed_lvl_cards_1)
                                print(f"Сумма левелов: {sum(game_blue_choosed_lvl_cards_1)}")
                                print(f"Сумма: { blue_card_lvls_sum1}")
                                print(f"Лвл красной карты: {game_table_red_cards_lvl[0]}")

                                if game_blue_inventory_mast[card_number] == game_table_red_cards_mast[0]:
                                    print(game_blue_inventory_mast[card_number])
                                    print(game_table_red_cards_mast[0])
                                    print(game_table_red_cards_lvl[0])
                                    game_blue_choosed_lvl_cards_1.append(game_blue_inventory_lvl[card_number])
                                    game_blue_choosed_mast_cards_1.append(game_blue_inventory_mast[card_number])
                                    print("Карта добавлена P1")
                                    game_blue_cards_names_del = game_canvas.create_image(830, 425, image = game_inventory_blue_cards_images[card_number])
                                    blue_card_lvls_sum1 += game_blue_inventory_lvl[card_number]
                                    game_blue_cards_on_table_deleting.append(game_blue_cards_names_del)
                                    blue_card_index_deleting.append(card_number)
                                    blue_card_index_deleting.sort(reverse = True)
                                    print(f"Карты для удаления :{blue_card_index_deleting}")
                                    game_canvas.move(card_numbers_massive[card_number], 10000, 0)
                            else:
                                if game_blue_inventory_mast[card_number] == game_table_red_cards_mast[1] and blue_card_lvls_sum2 < game_table_red_cards_lvl[1] and len(game_blue_choosed_lvl_cards_2) < 2:
                                    game_blue_choosed_lvl_cards_2.append(game_blue_inventory_lvl[card_number])
                                    game_blue_choosed_mast_cards_2.append(game_blue_inventory_mast[card_number])
                                    blue_card_lvls_sum2 += game_blue_inventory_lvl[card_number]
                                    game_blue_cards_names_del = game_canvas.create_image(365, 375, image = game_inventory_blue_cards_images[card_number])
                                    blue_card_index_deleting.append(card_number)
                                    print("Карта добавлена P2")
                                    game_blue_cards_on_table_deleting.append(game_blue_cards_names_del)
                                    blue_card_index_deleting.sort(reverse=True)
                                    print(blue_card_index_deleting)
                                    game_canvas.move(card_numbers_massive[card_number], 10000, 0)

                        elif len(game_table_red_cards_mast) == 1:
                            if game_blue_inventory_mast[card_number] == game_table_red_cards_mast[0] and blue_card_lvls_sum1 < game_table_red_cards_lvl[0] and len(game_blue_choosed_lvl_cards_1) < 2:
                                game_blue_choosed_lvl_cards_1.append(game_blue_inventory_lvl[card_number])
                                game_blue_choosed_mast_cards_1.append(game_blue_inventory_mast[card_number])
                                blue_card_lvls_sum1 += game_blue_inventory_lvl[card_number]
                                game_blue_cards_names_del = game_canvas.create_image(365, 375, image=game_inventory_blue_cards_images[card_number])
                                blue_card_index_deleting.append(card_number)
                                print("Карта добавлена P3")
                                game_blue_cards_on_table_deleting.append(game_blue_cards_names_del)
                                blue_card_index_deleting.sort(reverse=True)
                                print(blue_card_index_deleting)
                                game_canvas.move(card_numbers_massive[card_number], 10000, 0)

                        else:
                            print('Не подходит ни к одному из критериев')
                    else:
                        print('Не подходит')

                else:
                    print('Не работает')
            def game_seen_card_close():
                game_canvas.delete(gray_bg)
                game_canvas.delete(seen_card)

                seen_use_button.destroy()
                seen_close_button.destroy()


            seen_use_button = ttk.Button(game_canvas, text = "Использовать", width = 38, command = game_card_use)
            seen_use_button.place(relx = .5, rely = .7, anchor = CENTER)

            seen_close_button = ttk.Button(game_canvas, text = "Закрыть", width = 38, command = game_seen_card_close)
            seen_close_button.place(relx = .5, rely = .75, anchor = CENTER)

        oponent_card1 = 0
        oponent_card2 = 0
        oponent_card3 = 0
        oponent_card4 = 0
        oponent_card5 = 0

        global oponent_cards_massive
        oponent_cards_massive = [oponent_card1, oponent_card2, oponent_card3, oponent_card4, oponent_card5]

        for i1 in range(5):
            if game_blue_inventory_mast[i1] == 1:
                mast_swap = blue_net_inventory_images
                game_table_mast_swap = game_blue_net_table_cards_images

            elif game_blue_inventory_mast[i1] == 2:
                mast_swap = blue_system_inventory_images
                game_table_mast_swap = game_blue_sys_table_cards_images

            if game_red_inventory_mast[i1] == 1:
                mast_swap2 = red_net_inventory_images

            elif game_red_inventory_mast[i1] == 2:
                mast_swap2 = red_system_inventory_images

            image_index_swap = game_blue_inventory_lvl[i1] - (game_blue_inventory_lvl[i1] // 2 + 1)
            image_index_swap2 = game_red_inventory_lvl[i1] - (game_red_inventory_lvl[i1] // 2 + 1)
            card_numbers_massive[i1] = game_canvas.create_image(cords_blue_place_massive_x[i1],
                                                                cords_blue_place_massive_y[i1],
                                                                image=mast_swap[image_index_swap])

            game_canvas.tag_bind(card_numbers_massive[i1], "<Button-3>", lambda event, card_index=i1: card_move_chooser(card_index))

            oponent_cards_massive[i1] = game_canvas.create_image(cords_red_place_massive_x[i1], cords_red_place_massive_y[i1],
                                     image=red_oponent_card)

            game_inventory_red_cards_images.append(mast_swap2[image_index_swap2])

            game_inventory_blue_cards_images.append(game_table_mast_swap[image_index_swap])

        return game_inventory_red_cards_images

    start_count_time = time.time()
    back_counter_elif = -1
    start_time = time.time()
    start_time_count = 0
    count_back_3_counter = 0
    count_back_2_counter = 0
    count_back_1_counter = 0
    count_back_GO_counter = 0
    count_back_GO_cleaner_counter = 0

    global game_table_red_cards_mast
    global game_table_red_cards_lvl

    game_table_red_cards_lvl = []
    game_table_red_cards_mast = []
    red_turn_cards_count = 0

    game_table_red_cards_images = []

    cards_reset_counter = 0
    k_counter = 0
    i_counter = 0

    random_red_turn_cards_count_counter = 0

    blue_turn_start_count = 0

    start_blue_time_count = 0

    game_inventory_red_cards_images = cards_display()

    game_blue_turn_ready_count = 0

    game_blue_turn_start_count = 0

    game_round_resoult = -1

    game_round_resoults_counting = 0


    global game_playing
    game_playing = 1

    i3_count = 0

    def game_ready_turn(event):
        global game_blue_turn_ready_count
        game_blue_turn_ready_count = 1

    ready_button = game_canvas.create_image(1110, -100, image = game_ready_image)
    game_canvas.tag_bind(ready_button, "<Button-1>", game_ready_turn)

    def reset_game_state():
        global start_count_time, back_counter_elif, start_time, start_time_count
        global count_back_3_counter, count_back_2_counter, count_back_1_counter
        global count_back_GO_counter, count_back_GO_cleaner_counter
        global game_process1, game_process2
        global cards_reset_counter
        global game_inventory_red_cards_images
        global game_red_turn_counter
        global k_counter
        global i_counter
        global random_red_turn_cards_count_counter
        global blue_turn_start_count
        global start_blue_time_count
        global game_blue_turn_ready_count
        global game_blue_turn_start_count
        global ready_button

        global game_red_inventory_lvl
        global game_red_inventory_mast

        global game_round_resoults_counter

        global game_round_resoult
        global game_round_resoults_counting
        global cords_blue_place_massive_x
        global cords_blue_place_massive_y
        global card_numbers_massive
        global i3_count
        global card_move_chooser
        global bb_counter

        global blue_card_index_deleting

        global game_blue_inventory_lvl
        global game_blue_inventory_mast

        global game_card_circle_range

        global game_blue_cards_names_del

        global card_del_index

        global game_blue_cards_on_table_deleting

        global next_turn_time_counter
        global resoult_image
        global game_playing
        global func_clearing
        global next_turn
        global start_time
        global pos_mover

        global game_inventory_blue_cards_images
        global animation_states
        global oponent_cards_massive

        start_count_time = time.time()
        back_counter_elif = -1
        start_time = time.time()
        start_time_count = 0
        count_back_3_counter = 0
        count_back_2_counter = 0
        count_back_1_counter = 0
        count_back_GO_counter = 0
        count_back_GO_cleaner_counter = 0

        game_table_red_cards_mast = []
        red_turn_cards_count = 0
        game_table_red_cards_images = []
        cards_reset_counter = 0
        game_red_turn_counter = 0
        k_counter = 0
        i_counter = 0
        random_red_turn_cards_count_counter = 0

        blue_turn_start_count = 0

        start_blue_time_count = 0

        game_blue_turn_ready_count = 0

        game_blue_turn_start_count = 0

        game_round_resoults_counter = 0

        game_round_resoult = -1

        game_round_resoults_counting = 0

        i3_count = 0

        bb_counter = 0

        pos_mover = 2

        cords_blue_place_massive_x = [300, 900, 450, 750, 600]
        cords_blue_place_massive_y = [810, 810, 790, 790, 760]

        game_card_circle_range = 0

        red_card_on_table1 = 0
        red_card_on_table2 = 0


        global game_red_cards_on_table
        global game_red_cards_on_table_deleting

        next_turn_time_counter = 999999999999

        game_red_cards_on_table = [red_card_on_table1,red_card_on_table2]

        game_red_cards_on_table_deleting = []

        ready_button = game_canvas.create_image(1110, -100, image=game_ready_image)
        game_canvas.tag_bind(ready_button, "<Button-1>", game_ready_turn)

    reset_game_state()

    def func_clearing():
        print("ОЧИСТКА")

    def gameplay():
        global func_clearing
        global game_count_back3
        global game_count_back2
        global game_count_back1
        global game_count_backGO
        global count_back_3_counter
        global count_back_2_counter
        global count_back_1_counter
        global count_back_GO_counter
        global count_back_GO_cleaner_counter
        global start_time_count
        global game_process2
        global game_red_turn
        global cards_reset_counter
        global game_inventory_red_cards_images
        global game_red_turn_counter
        global k_counter
        global i_counter
        global random_red_turn_cards_count_counter
        global random_red_turn_cards_count
        global blue_turn_start_count
        global blue_turn
        global start_blue_time_count
        global start_blue_time
        global game_blue_turn_ready_count
        global ready_button
        global game_blue_turn_start_count

        global game_round_resoults_counter
        global game_round_resoult
        global game_round_resoults_counting
        global card_numbers_massive
        global cords_blue_place_massive_x
        global cords_blue_place_massive_y
        global card_move_chooser
        global blue_card_index_deleting
        global bb_counter
        global game_blue_inventory_lvl
        global game_blue_inventory_mast
        global i3_count

        global game_card_circle_range

        global game_red_cards_on_table
        global game_red_cards_on_table_deleting
        global game_red_inventory_mast
        global game_blue_cards_names_del

        global game_blue_cards_on_table_deleting

        global card_del_index
        global next_turn_time_counter
        global resoult_image
        global game_playing
        global next_turn
        global start_time
        global pos_mover

        global game_inventory_blue_cards_images

        global game_red_inventory_lvl
        global animation_states

        global oponent_cards_massive

        animation_states = {
            'countdown_shown': False,
            'red_turn_shown': False,
            'blue_turn_shown': False,
            'result_shown': False,
            'new_turn_shown': False
        }

        def reset_animation_states():
            for key in animation_states:
                animation_states[key] = False

        def update_red_cards_images():
            red_cards_images = []

            for i in range(len(game_red_inventory_lvl)):
                if game_red_inventory_mast[i] == 1:
                    mast_swap = red_net_inventory_images
                elif game_red_inventory_mast[i] == 2:
                    mast_swap = red_system_inventory_images

                image_index = game_red_inventory_lvl[i] - (game_red_inventory_lvl[i] // 2 + 1)
                red_cards_images.append(mast_swap[image_index])

            return red_cards_images

        if start_time_count == 0:
            if not animation_states['countdown_shown'] and time.time() - start_time >= 1 and time.time() - start_time <= 1.5:
                if count_back_3_counter == 0:
                    game_count_back3 = game_canvas.create_image(600,400, image = game_counter_3)
                    count_back_3_counter = 1
                    pygame.mixer.Sound.play(game_count_sound)

                    animation_states['countdown_shown'] = True

                elif count_back_3_counter >= 1:
                    pass

            elif not animation_states['countdown_shown'] and time.time() - start_time >= 2 and time.time() - start_time <= 2.5:
                if count_back_2_counter == 0:
                    game_canvas.delete(game_count_back3)
                    game_count_back2 = game_canvas.create_image(600,400, image = game_counter_2)
                    count_back_2_counter = 1
                    pygame.mixer.Sound.play(game_count_sound)

                    animation_states['countdown_shown'] = True

                elif count_back_2_counter >= 1:
                    pass


            elif not animation_states['countdown_shown'] and time.time() - start_time >= 3 and time.time() - start_time <= 3.5:
                if count_back_1_counter == 0:
                    game_canvas.delete(game_count_back2)
                    game_count_back1 = game_canvas.create_image(600, 400, image=game_counter_1)
                    count_back_1_counter = 1
                    pygame.mixer.Sound.play(game_count_sound)

                    animation_states['countdown_shown'] = True

                elif count_back_1_counter >= 1:
                    pass

            elif not animation_states['countdown_shown'] and time.time() - start_time >= 4 and time.time() - start_time <= 4.5:
                if count_back_GO_counter == 0:
                    game_canvas.delete(game_count_back1)
                    game_count_backGO = game_canvas.create_image(600, 400, image=game_counter_GO)
                    count_back_GO_counter = 1
                    pygame.mixer.Sound.play(game_go_sound)

                    animation_states['countdown_shown'] = True

                elif count_back_GO_counter >= 1:
                     pass

            elif not animation_states['countdown_shown'] and time.time() - start_time >= 5 and time.time() - start_time <= 5.5:
                if count_back_GO_cleaner_counter == 0:
                    game_canvas.delete(game_count_backGO)
                    count_back_GO_cleaner_counter = 1

                    animation_states['countdown_shown'] = True

                elif count_back_GO_cleaner_counter >= 1:
                    pass
                start_time_count = 1

        if game_playing == 1:
            if not animation_states['red_turn_shown'] and start_time_count == 1 and time.time() - start_time >= 5.6:
                if time.time() - start_time >= 5.6 and time.time() - start_time <= 5.62:
                    global game_red_turn
                    game_red_turn = game_canvas.create_image(600,400, image = game_red_turn_image)
                    pygame.mixer.Sound.play(game_count_sound)

                    animation_states['red_turn_shown'] = True

                elif time.time() - start_time >= 6.6 and time.time() - start_time <= 7:
                    game_canvas.delete(game_red_turn)
                    game_red_turn_counter += 1

                if random_red_turn_cards_count_counter == 0:
                    random_red_turn_cards_count = random.randint(1,2)
                    random_red_turn_cards_count_counter += 1
                else:
                    pass

                red_turn_cards_count = 0

                if k_counter < random_red_turn_cards_count:
                    for k in range(random_red_turn_cards_count):
                        random_red_card_choice = random.randint(0, len(game_red_inventory_lvl)-1)

                        game_table_red_cards_lvl.append(game_red_inventory_lvl[random_red_card_choice])
                        game_table_red_cards_mast.append(game_red_inventory_mast[random_red_card_choice])

                        print(game_red_inventory_lvl)
                        game_red_inventory_lvl.pop(random_red_card_choice-1)

                        game_table_red_cards_images.append(game_inventory_red_cards_images[random_red_card_choice])
                        print(game_table_red_cards_images)
                        k_counter += 1

                else:
                    oponent_cards_counter = 0
                    game_x_red_card_table_display = [400, 800]
                    global i_counter

                    i_counter = 0
                    x_counter = -1
                    if i_counter <= len(game_table_red_cards_images):
                        for i in range(len(game_table_red_cards_images)):
                            oponent_cards_counter -= 1
                            if game_red_turn_counter == 20:
                                x_counter += 1
                                if len(game_table_red_cards_images) == 2 and x_counter >= 1:
                                    x_counter = 1

                                if len(game_table_red_cards_images) == 1:
                                    x_counter = 0

                                game_red_cards_on_table[i] = game_canvas.create_image(game_x_red_card_table_display[i],400, image = game_table_red_cards_images[i-1])
                                game_red_cards_on_table_deleting.append(game_red_cards_on_table[i])
                                game_canvas.move(oponent_cards_massive[oponent_cards_counter], 2000, 0)

                                i_counter += 1

                                blue_turn_start_count = 1
                        else:
                            if start_blue_time_count == 0:
                                start_blue_time = time.time()
                                start_blue_time_count = 1

                            else:
                                if not animation_states['blue_turn_shown'] and time.time() - start_blue_time > 3.5 and time.time() - start_blue_time < 3.52:
                                    blue_turn = game_canvas.create_image(600,400, image = game_blue_turn_image)
                                    pygame.mixer.Sound.play(game_count_sound)
                                    animation_states['blue_turn_shown'] = True

                                elif time.time() - start_blue_time >= 4.6 and time.time() - start_blue_time < 5.6:
                                    game_canvas.delete(blue_turn)
                                    game_canvas.move(ready_button, 0, pos_mover)
                                    global game_blue_turn_start_count
                                    game_blue_turn_start_count = 1

                                if game_blue_turn_ready_count == 1:
                                    next_turn_time_counter = time.time()
                                    global game_blue_choosed_lvl_cards_1
                                    global game_blue_choosed_lvl_cards_2
                                    if len(game_table_red_cards_lvl) == 2:
                                        if not animation_states['result_shown'] and sum(game_blue_choosed_lvl_cards_1) >= game_table_red_cards_lvl[0] and sum(game_blue_choosed_lvl_cards_2) >= game_table_red_cards_lvl[1]:
                                            if game_round_resoults_counter == 0:
                                                resoult_image = game_canvas.create_image(600,400, image = game_win_image)
                                                pygame.mixer.Sound.play(game_go_sound)
                                                game_round_resoults_counter += 1
                                                game_round_resoult = 1
                                                animation_states['result_shown'] = True
                                        else:
                                            if not animation_states['result_shown'] and game_round_resoults_counter == 0:
                                                resoult_image = game_canvas.create_image(600, 400, image=game_lose_image)
                                                pygame.mixer.Sound.play(game_count_sound)
                                                game_round_resoults_counter += 1
                                                game_round_resoult = 0
                                                animation_states['result_shown'] = True

                                    elif len(game_table_red_cards_lvl) == 1:
                                        if not animation_states['result_shown'] and sum(game_blue_choosed_lvl_cards_1) >= game_table_red_cards_lvl[0]:
                                            if game_round_resoults_counter == 0:
                                                resoult_image = game_canvas.create_image(600, 400, image=game_win_image)
                                                pygame.mixer.Sound.play(game_go_sound)
                                                game_round_resoults_counter += 1
                                                game_round_resoult = 1
                                                animation_states['result_shown'] = True
                                        else:
                                            if not animation_states['result_shown'] and game_round_resoults_counter == 0:
                                                resoult_image = game_canvas.create_image(600, 400, image=game_lose_image)
                                                pygame.mixer.Sound.play(game_count_sound)
                                                game_round_resoults_counter += 1
                                                game_round_resoult = 0
                                                animation_states['result_shown'] = True

                                    if bb_counter < len(blue_card_index_deleting):
                                        for bb in sorted(blue_card_index_deleting, reverse=True):
                                            if bb < len(game_blue_inventory_lvl):
                                                game_blue_inventory_lvl.pop(bb)
                                                game_blue_inventory_mast.pop(bb)
                                        bb_counter = len(blue_card_index_deleting)

                                    if game_round_resoult == 1:
                                        print(f"В цикле {game_red_inventory_lvl}")
                                        for r in range(5-len(game_red_inventory_lvl)-1):
                                            game_random_red_card_lvl = random.choice([2,4,6,8,10])
                                            game_random_red_card_mast = random.randint(1,2)
                                            game_red_inventory_lvl.append(game_random_red_card_lvl)
                                            game_red_inventory_mast.append(game_random_red_card_mast)

                                        game_inventory_red_cards_images = update_red_cards_images()

                                        for b in range(5-len(game_blue_inventory_lvl)):
                                            print(f"В цикле 1 {game_blue_inventory_lvl}")
                                            game_random_blue_card_lvl = random.choice([2,4,6,8,10])
                                            game_random_blue_card_mast = random.randint(1,2)
                                            game_blue_inventory_lvl.append(game_random_blue_card_lvl)
                                            game_blue_inventory_mast.append(game_random_blue_card_mast)

                                    elif game_round_resoult == 0:
                                        print(f"В цикле {game_red_inventory_lvl}")
                                        for r1 in range(5 - len(game_red_inventory_lvl)):
                                            game_random_red_card_lvl = random.choice([2, 4, 6, 8, 10])
                                            game_random_red_card_mast = random.randint(1, 2)
                                            game_red_inventory_lvl.append(game_random_red_card_lvl)
                                            game_red_inventory_mast.append(game_random_red_card_mast)
                                            game_round_resoults_counting = 1

                                        game_inventory_red_cards_images = update_red_cards_images()

                                        for b1 in range(5 - len(game_blue_inventory_lvl)-1):
                                            print(f"В цикле 2 {game_blue_inventory_lvl}")
                                            game_random_blue_card_lvl = random.choice([2, 4, 6, 8, 10])
                                            game_random_blue_card_mast = random.randint(1, 2)
                                            game_blue_inventory_lvl.append(game_random_blue_card_lvl)
                                            game_blue_inventory_mast.append(game_random_blue_card_mast)
                                            game_round_resoults_counting = 1

                                    if 1 == 1:  # game_round_resoults_counting
                                        if i3_count < 5:
                                            for i3 in range(5):
                                                game_canvas.delete(card_numbers_massive[i3])
                                                i3_count += 1

                                        if game_round_resoult == 0:
                                            game_card_circle_range = 4
                                        elif game_round_resoult == 1:
                                            game_card_circle_range = 5
                                        game_inventory_blue_cards_images.clear()

                                        for i2 in range(game_card_circle_range):
                                            if game_blue_inventory_mast[i2] == 1:
                                                mast_swap = blue_net_inventory_images
                                                game_table_mast_swap = game_blue_net_table_cards_images
                                            elif game_blue_inventory_mast[i2] == 2:
                                                mast_swap = blue_system_inventory_images
                                                game_table_mast_swap = game_blue_sys_table_cards_images

                                            image_index_swap = game_blue_inventory_lvl[i2] - (game_blue_inventory_lvl[i2] // 2 + 1)

                                            card_numbers_massive[i2] = game_canvas.create_image(cords_blue_place_massive_x[i2],cords_blue_place_massive_y[i2],image=mast_swap[image_index_swap])

                                            game_canvas.tag_bind(card_numbers_massive[i2], "<Button-3>",
                                                                 lambda event, card_index=i2: card_move_chooser(
                                                                     card_index))

                                            game_inventory_blue_cards_images.append(game_table_mast_swap[image_index_swap])

                                    else:
                                        print(game_round_resoults_counting)


                                    for kkk in game_red_cards_on_table_deleting:
                                        game_canvas.delete(kkk)

                                    game_red_cards_on_table_deleting.clear()


                                    for bbb in game_blue_cards_on_table_deleting:
                                        game_canvas.delete(bbb)

                                    game_blue_cards_on_table_deleting.clear()

                                    game_blue_turn_ready_count = 0

                                if not animation_states['new_turn_shown'] and time.time() - next_turn_time_counter >= 3 and time.time() - next_turn_time_counter <= 3.02:
                                    game_canvas.delete(resoult_image)
                                    next_turn = game_canvas.create_image(600, 400, image = game_next_turn_image)
                                    pygame.mixer.Sound.play(game_count_sound)
                                    game_playing = 0
                                    animation_states['new_turn_shown'] = True

                                if time.time() - next_turn_time_counter >= 4 and time.time() - next_turn_time_counter <= 4.02:
                                    game_canvas.delete(next_turn)
                                    global blue_card_lvls_sum1
                                    global blue_card_lvls_sum2
                                    global game_blue_choosed_mast_cards_1
                                    global game_blue_choosed_mast_cards_2
                                    k_counter = 0
                                    x_counter = -1
                                    i_counter = 0
                                    blue_turn_start_count = 0
                                    game_blue_turn_start_count = 0
                                    blue_turn_start_count = 0
                                    game_blue_turn_ready_count = 0
                                    game_table_red_cards_images.clear()
                                    start_time = time.time()
                                    game_red_turn_counter = 0
                                    start_blue_time_count = 0
                                    game_canvas.move(ready_button, 0, -60)
                                    pos_mover = 1
                                    game_table_red_cards_lvl.clear()
                                    game_blue_choosed_lvl_cards_1.clear()
                                    game_blue_choosed_lvl_cards_2.clear()
                                    game_round_resoults_counter = 0
                                    bb_counter = 0
                                    blue_card_index_deleting.clear()
                                    i3_count = 0
                                    game_table_red_cards_mast.clear()
                                    blue_card_lvls_sum1 = 0
                                    blue_card_lvls_sum2 = 0
                                    game_blue_choosed_mast_cards_1.clear()
                                    game_blue_choosed_mast_cards_2.clear()

        if len(game_blue_inventory_lvl) == 0 or len(game_red_inventory_lvl) == 0:
            game_root.after_cancel(game_process2)

        else:
            game_playing = 1
            game_process2 = game_root.after(16, gameplay)
            reset_animation_states()

            i_counter = 0

    gameplay()

def directory_open():

    cords_y_massive = [-840, -600, -360]

    button_sound.play()

    directory_bg_x = 402
    directory_bg_y = 444

    start_card_x = 700
    start_card_y = 1000

    direct_card_x = 211.5
    direct_card_y = 393

    directory_root = tkinter.Toplevel()
    directory_root.geometry("800x800")
    directory_canvas = Canvas(directory_root, width = 800, height = 800, background = "white")
    directory_canvas.place(relx = .5, rely = .5, anchor = CENTER)
    directory_canvas.create_image(directory_bg_x, directory_bg_y, image = directory_bg_image)

    directory_card_canvas1 = Canvas(directory_root, width = 423, height = 786, background = "white")
    directory_card_canvas1.create_image(direct_card_x, direct_card_y, image = directory_table_image)

    directory_card_canvas2 = Canvas(directory_root, width = 423, height = 786, background = "white")
    directory_card_canvas2.create_image(direct_card_x, direct_card_y, image = directory_table_image)

    directory_card_canvas3 = Canvas(directory_root, width = 423, height = 786, background = "white")
    directory_card_canvas3.create_image(direct_card_x, direct_card_y, image = directory_table_image)

    directory_card_canvas4 = Canvas(directory_root, width = 423, height = 786, background = "white")
    directory_card_canvas4.create_image(direct_card_x, direct_card_y, image = directory_table_image)

    directory_card_canvas_massive = [directory_card_canvas1, directory_card_canvas2, directory_card_canvas3, directory_card_canvas4]

    directory_card_canvas1.place(relx=.728, rely=.5, anchor=CENTER)

    directory_info_label = ttk.Label(directory_root, text = "Информация", font = "Arial, 25", background = "white")
    directory_info_label.place(relx = .23, rely = .23, anchor = CENTER)

    directory_canvas.create_image(184, 475, image=white_bg)
    pygame.mixer.Sound.play(button_sound)

    def func_n2b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,450, image = info_n2b_image)

    def func_n4b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,370, image = info_n4b_image)

    def func_n6b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,400, image = info_n6b_image)

    def func_n8b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,370, image = info_n8b_image)

    def func_n10b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,450, image = info_n10b_image)

    def func_s2b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,450, image = info_s2b_image)

    def func_s4b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,340, image = info_s4b_image)

    def func_s6b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,340, image = info_s6b_image)

    def func_s8b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,350, image = info_s8b_image)

    def func_s10b(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,400, image = info_s10b_image)

    def func_n2r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,350, image = info_n2r_image)

    def func_n4r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,300, image = info_n4r_image)

    def func_n6r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,370, image = info_n6r_image)

    def func_n8r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,390, image = info_n8r_image)

    def func_n10r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,370, image = info_n10r_image)

    def func_s2r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,350, image = info_s2r_image)

    def func_s4r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,450, image = info_s4r_image)

    def func_s6r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,370, image = info_s6r_image)

    def func_s8r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,470, image = info_s8r_image)

    def func_s10r(event):
        pygame.mixer.Sound.play(button_sound)
        directory_canvas.create_image(185,480, image = white_bg)
        directory_canvas.create_image(185,350, image = info_s10r_image)

    card_fuct_color_parametr = [func_n2b, func_n4b, func_n6b, func_n8b, func_n10b, func_s2b, func_s4b,
                                func_s6b, func_s8b, func_s10b, func_n2r, func_n4r, func_n6r, func_n8r,
                                func_n10r, func_s2r, func_s4r, func_s6r, func_s8r, func_s10r]

    card_fuct_mast_parametr = [func_n2b, func_n4b, func_n6b, func_n8b, func_n10b, func_n2r, func_n4r, func_n6r,
                               func_n8r, func_n10r, func_s2b, func_s4b, func_s6b, func_s8b, func_s10b, func_s2r,
                               func_s4r, func_s6r, func_s8r, func_s10r]

    card_fuct_lvl_parametr = [func_n2b, func_s2b, func_n4b, func_s4b, func_n6b, func_s6b, func_n8b,
                              func_s8b, func_n10b, func_s10b, func_n2r, func_s2r, func_n4r, func_s4r,
                              func_n6r, func_s6r, func_n8r, func_s8r, func_n10r, func_s10r]

    directory_labels_y_cord = 0.3

    #for k in range(17):
        #directory_labels_massive[k] = ttk.Label(directory_canvas, text = "", font = "Arial, 15", background = "white")
        #directory_labels_massive[k].place(relx = .23, rely = directory_labels_y_cord, anchor = CENTER)

        #directory_labels_y_cord += 0.04

    def directory_root_close():
        button_sound.play()
        directory_root.destroy()

    def filtr_uploud():
        button_sound.play()
        filtr_parametr = filtr_input_get.get()
        filtr_slider_count = 0
        p = -1
        slider_y_cord = 145
        slider_x_cord = 105
        canvas_counter = 0
        function_counter = -1

        filtr_slider_count1 = 0
        p1 = -1
        slider_y_cord1 = 145
        slider_x_cord1 = 105
        canvas_counter1 = 0
        function_counter1 = -1

        filtr_slider_count2 = 0
        p2 = -1
        slider_y_cord2 = 145
        slider_x_cord2 = 105
        canvas_counter2 = 0
        function_counter2 = -1

        for i in range(10):
            if filtr_parametr == "По цвету":
                function_counter += 1
                canvas_switch = directory_card_canvas_massive[canvas_counter]
                filtr_slider_count += 1
                slider_x_cord = 105
                p += 1
                slider_card_massive[p] = canvas_switch.create_image(slider_x_cord, slider_y_cord, image = card_parametr1[p])
                canvas_switch.tag_bind(slider_card_massive[p], "<Button-1>", card_fuct_color_parametr[function_counter])
                p += 1
                slider_x_cord = 325
                function_counter += 1
                slider_card_massive[p] = canvas_switch.create_image(slider_x_cord, slider_y_cord, image = card_parametr1[p])
                canvas_switch.tag_bind(slider_card_massive[p], "<Button-1>", card_fuct_color_parametr[function_counter])
                slider_y_cord += 245

                if filtr_slider_count == 3:
                    filtr_slider_count = 0
                    slider_y_cord = 145
                    canvas_counter += 1

            elif filtr_parametr == "По масти":
                function_counter1 += 1
                canvas_switch = directory_card_canvas_massive[canvas_counter1]
                filtr_slider_count1 += 1
                slider_x_cord1 = 105
                p1 += 1
                slider_card_massive[p1] = canvas_switch.create_image(slider_x_cord1, slider_y_cord1,image=card_parametr2[p1])
                canvas_switch.tag_bind(slider_card_massive[p1], "<Button-1>", card_fuct_mast_parametr[function_counter1])
                p1 += 1
                slider_x_cord1 = 325
                function_counter1 += 1
                slider_card_massive[p1] = canvas_switch.create_image(slider_x_cord1, slider_y_cord1,image=card_parametr2[p1])
                canvas_switch.tag_bind(slider_card_massive[p1], "<Button-1>", card_fuct_mast_parametr[function_counter1])
                slider_y_cord1 += 245

                if filtr_slider_count1 == 3:
                    filtr_slider_count1 = 0
                    slider_y_cord1 = 145
                    canvas_counter1 += 1
            elif filtr_parametr == "По уровню":
                function_counter2 += 1
                canvas_switch = directory_card_canvas_massive[canvas_counter2]
                filtr_slider_count2 += 1
                slider_x_cord2 = 105
                p2 += 1
                slider_card_massive[p2] = canvas_switch.create_image(slider_x_cord2, slider_y_cord2,image=card_parametr3[p2])
                canvas_switch.tag_bind(slider_card_massive[p2], "<Button-1>", card_fuct_lvl_parametr[function_counter2])
                p2 += 1
                slider_x_cord2 = 325
                function_counter2 += 1
                slider_card_massive[p2] = canvas_switch.create_image(slider_x_cord2, slider_y_cord2,image=card_parametr3


                [p2])
                canvas_switch.tag_bind(slider_card_massive[p2], "<Button-1>", card_fuct_lvl_parametr[function_counter2])
                slider_y_cord2 += 245

                if filtr_slider_count2 == 3:
                    filtr_slider_count2 = 0
                    slider_y_cord2 = 145
                    canvas_counter2 += 1

    htp_canvas = Canvas(directory_root, width = 800, height = 800, background = "black")
    htp_canvas.create_image(400, 380, image = game_rules_massive[0])

    def how_to_play():
        global game_rules_counter
        game_rules_counter = 0
        pygame.mixer.Sound.play(button_sound)

        htp_canvas.place(relx = .5, rely = .5, anchor = CENTER)

        def Next_Rule():
            pygame.mixer.Sound.play(button_sound)
            global game_rules_counter
            game_rules_counter += 1

            if game_rules_counter > 8:
                game_rules_counter = 8

            htp_canvas.create_image(400, 380, image=game_rules_massive[game_rules_counter])

        def Back_Rule():
            pygame.mixer.Sound.play(button_sound)
            global game_rules_counter
            game_rules_counter -= 1

            if game_rules_counter < 0:
                game_rules_counter = 0

            htp_canvas.create_image(400, 380, image=game_rules_massive[game_rules_counter])

        def Back():
            pygame.mixer.Sound.play(button_sound)
            htp_canvas.place(relx=100, rely=.5, anchor=CENTER)

            directory_back_button.place(relx = .12, rely = .05, anchor = CENTER)
            directory_howtoplay_button.place(relx = .34, rely = .05, anchor = CENTER)
            directory_filtr_label.place(relx = .115, rely = .11, anchor = CENTER)
            directory_combobox.place(relx = .3, rely = .112, anchor = CENTER)
            directory_update_button.place(relx = .42, rely = .112, anchor = CENTER)
            directory_button_up.place(relx = .728, rely = .03, anchor = CENTER)
            directory_button_down.place(relx = .728, rely = .97, anchor = CENTER)

            Next_button.place(relx=100, rely=.97, anchor=CENTER)
            Back_button.place(relx=100, rely=.97, anchor=CENTER)
            Close_button.place(relx=100, rely=.03, anchor=CENTER)

        Next_button = ttk.Button(directory_root, text = "Далее   🠞", width = 20, command = Next_Rule)
        Next_button.place(relx = .89, rely = .97, anchor = CENTER)

        Back_button = ttk.Button(directory_root, text="🠜   Назад", width=20, command = Back_Rule)
        Back_button.place(relx=.11, rely=.97, anchor=CENTER)

        Close_button = ttk.Button(directory_root, text="🠜 Вернуться", width=20, command = Back)
        Close_button.place(relx=.1, rely=.03, anchor=CENTER)

        directory_back_button.place(relx = 100, rely = .11, anchor = CENTER)
        directory_howtoplay_button.place(relx = 100, rely = .11, anchor = CENTER)
        directory_filtr_label.place(relx = 100, rely = .11, anchor = CENTER)
        directory_combobox.place(relx=100, rely=.112, anchor=CENTER)
        directory_update_button.place(relx=100, rely=.112, anchor=CENTER)
        directory_button_up.place(relx=100, rely=.03, anchor=CENTER)
        directory_button_down.place(relx=100, rely=.97, anchor=CENTER)

    directory_back_button = ttk.Button(directory_canvas, text = "🠈 Назад   ", width = 24, command = directory_root_close)
    directory_back_button.place(relx = .12, rely = .05, anchor = CENTER)

    directory_howtoplay_button = ttk.Button(directory_canvas, text = "Как играть?", width = 24, command = how_to_play)
    directory_howtoplay_button.place(relx = .34, rely = .05, anchor = CENTER)

    directory_filtr_label = ttk.Label(directory_root, text = "Фильтры:", font = "Arial, 25", background = '#B0E0E6')
    directory_filtr_label.place(relx = .115, rely = .11, anchor = CENTER)

    directory_combobox = ttk.Combobox(directory_root, values = directory_combobox_massive, width = 19, textvariable = filtr_input_get)
    directory_combobox.delete(0, END)
    directory_combobox.insert(0, "По цвету")
    directory_combobox.place(relx = .3, rely = .112, anchor = CENTER)

    directory_update_button = ttk.Button(directory_root, text = "⭯", width = 3, command = filtr_uploud)
    directory_update_button.place(relx = .42, rely = .112, anchor = CENTER)

    filtr_parametr3 = filtr_input_get.get()
    filtr_slider_count3 = 0
    p3 = -1
    slider_y_cord3 = 145
    slider_x_cord3 = 105
    canvas_counter3 = 0
    function_counter3 = -1

    for i in range(10):
        function_counter3 += 1
        canvas_switch = directory_card_canvas_massive[canvas_counter3]
        filtr_slider_count3 += 1
        slider_x_cord3 = 105
        p3 += 1
        slider_card_massive[p3] = canvas_switch.create_image(slider_x_cord3, slider_y_cord3, image=card_parametr1[p3])
        canvas_switch.tag_bind(slider_card_massive[p3], "<Button-1>", card_fuct_color_parametr[function_counter3])
        p3 += 1
        slider_x_cord3 = 325
        function_counter3 += 1
        slider_card_massive[p3] = canvas_switch.create_image(slider_x_cord3, slider_y_cord3, image=card_parametr1[p3])
        canvas_switch.tag_bind(slider_card_massive[p3], "<Button-1>", card_fuct_color_parametr[function_counter3])
        slider_y_cord3 += 245

        if filtr_slider_count3 == 3:
            filtr_slider_count3 = 0
            slider_y_cord3 = 145
            canvas_counter3 += 1

    def canvas_slider_up():
        button_sound.play()
        global directory_canvas_count

        directory_canvas_count -= 1
        if directory_canvas_count < 0:
            directory_canvas_count = 0

        directory_card_canvas_massive[directory_canvas_count].place(relx=.728, rely=.5, anchor=CENTER)
        kkk = 1
        for k in range(len(directory_card_canvas_massive) - directory_card_canvas_massive.index(directory_card_canvas_massive[directory_canvas_count])-1):
            kk = directory_card_canvas_massive.index(directory_card_canvas_massive[directory_canvas_count]) + kkk
            directory_card_canvas_massive[kk].place(relx = 100, rely = .5, anchor = CENTER)
            kkk += 1

    directory_button_up = ttk.Button(directory_root, text = '⯅', width = 66, command = canvas_slider_up)
    directory_button_up.place(relx = .728, rely = .03, anchor = CENTER)

    def canvas_slider_down():
        button_sound.play()
        global directory_canvas_count

        directory_canvas_count += 1
        if directory_canvas_count > 3:
            directory_canvas_count = 3


        directory_card_canvas_massive[directory_canvas_count].place(relx=.728, rely=.5, anchor=CENTER)
        kkk = 1
        for k in range(len(directory_card_canvas_massive) - directory_card_canvas_massive.index(directory_card_canvas_massive[directory_canvas_count])-1):
            kk = directory_card_canvas_massive.index(directory_card_canvas_massive[directory_canvas_count]) + kkk
            directory_card_canvas_massive[kk].place(relx = 100, rely = .5, anchor = CENTER)
            kkk += 1


    directory_button_down = ttk.Button(directory_root, text = '⯆', width = 66, command = canvas_slider_down)
    directory_button_down.place(relx = .728, rely = .97, anchor = CENTER)


def on_enter_play_button(event):
    play_button.config(text = "⯈     Играть     ⯇")
    button_select.play()

def on_leave_play_button(event):
    play_button.config(text = "Играть")

play_button = ttk.Button(main_root, text = "Играть", width = 35, command = game_open)
play_button.place(relx = .495, rely = .54, anchor = CENTER)
play_button.bind("<Enter>", on_enter_play_button)
play_button.bind("<Leave>", on_leave_play_button)

def on_enter_settings_button(event):
    settings_button.config(text = "⯈     Настройки     ⯇")
    button_select.play()

def on_leave_settings_button(event):
    settings_button.config(text = "Настройки")

settings_button = ttk.Button(main_root, text = "Настройки", width = 35, command =  settings_open)
settings_button.bind("<Enter>", on_enter_settings_button)
settings_button.bind("<Leave>", on_leave_settings_button)
settings_button.place(relx = .495, rely = .63, anchor = CENTER)

def on_enter_directory_button(event):
    directory_button.config(text = "⯈     Справочник     ⯇")
    button_select.play()

def on_leave_directory_button(event):
    directory_button.config(text = "Справочник")

directory_button = ttk.Button(main_root, text = "Справочник", width = 35, command = directory_open)
directory_button.bind("<Enter>", on_enter_directory_button)
directory_button.bind("<Leave>", on_leave_directory_button)
directory_button.place(relx = .495, rely = .72, anchor = CENTER)

def on_enter_exite_button(event):
    exite_button.config(text = "⯈     Выйти     ⯇")
    button_select.play()

def on_leave_exite_button(event):
    exite_button.config(text = "Выйти")

exite_button = ttk.Button(main_root, text = "Выйти", width = 35, command = main_root.destroy)
exite_button.bind("<Enter>", on_enter_exite_button)
exite_button.bind("<Leave>", on_leave_exite_button)
exite_button.place(relx = .495, rely = .81, anchor = CENTER)

main_root.mainloop()
pygame.mixer.music.stop()
pygame.quit()