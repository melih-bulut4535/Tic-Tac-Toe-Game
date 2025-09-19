# Name&Surname: Melih Bulut
# Date: 31.08.2022
# TIC TAC TOE GAME
import os
import sys
import tkinter as tk
from tkinter import colorchooser

import tkinter.messagebox

window = tk.Tk()

window.title('Tic Tac Toe')
frame = tk.Frame(master=window)
window.geometry("600x700")
frame.pack(pady=10)


def bg_color():
    global label
    bg_color1 = colorchooser.askcolor()[1]
    if bg_color1:
        window.configure(bg=bg_color1)
        label.config(bg=bg_color1)


def menu_color():
    menu_color1 = colorchooser.askcolor()[1]
    if menu_color1:
        frame1.config(bg=menu_color1)
        frame3.config(bg=menu_color1)
        frame4.config(bg=menu_color1)


counter = 3


def count_winner3():
    global counter, win_draw, winner_X, winner_O
    game_restart()
    winner_X = 0
    winner_O = 0
    win_draw = 0
    counter = 3


def count_winner5():
    global counter, win_draw, winner_X, winner_O
    game_restart()
    winner_X = 0
    winner_O = 0
    win_draw = 0
    counter = 5


def count_winner7():
    global counter, win_draw, winner_X, winner_O
    game_restart()
    winner_X = 0
    winner_O = 0
    win_draw = 0
    counter = 7


window.configure(bg='#1A2058')
label = tk.Label(master=frame, text="Tic Tac Toe Game", fg="#FFFFFF", font=("Arial", 25, "italic"), bg='#1A2058')
label.pack()

my_menu = tk.Menu(window)
options_menu = tk.Menu(window)
menu_winner = tk.Menu(window)

my_menu.add_cascade(label="Options", menu=options_menu)
options_menu.add_command(label="Background color", command=bg_color)
options_menu.add_command(label="Menu color", command=menu_color)
options_menu.add_cascade(label="Number of wins", menu=menu_winner)

menu_winner.add_command(label="Win in 3 games", command=count_winner3)
menu_winner.add_command(label="Win in 5 games", command=count_winner5)
menu_winner.add_command(label="Win in 7 games", command=count_winner7)

window.config(menu=my_menu)

frame1 = tk.Frame(master=window, borderwidth=2, relief=tk.SUNKEN, bg='#23aea3')
frame1.pack(padx=10, pady=10)
frame2 = tk.Frame(master=window, border=2, relief=tk.SUNKEN, bg='white')
frame2.pack(padx=40, pady=10)
frame3 = tk.Frame(master=window, border=2, relief=tk.SUNKEN, bg='#23aea3')
frame3.pack(padx=10, pady=10)
frame4 = tk.Frame(master=window, border=2, relief=tk.SUNKEN, bg='#23aea3')
frame4.pack(padx=27, pady=10)

player1 = tk.Label(window, text="Player 1 Name :", fg="white", bg="#1A2058", font=("Courier", 20, "bold"))
player1.place(x=20, y=200)
p1 = tk.Entry(window)
p1["font"] = "Courier", 15
p1.place(x=270, y=204)
player2 = tk.Label(window, text="Player 2 Name :", fg="white", bg="#1A2058", font=("Courier", 20, "bold"))
player2.place(x=20, y=250)
p2 = tk.Entry(window)
p2["font"] = "Courier", 15
p2.place(x=270, y=255)

button1 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(1))
button2 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(2))
button3 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(3))
button4 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(4))
button5 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(5))
button6 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(6))
button7 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(7))
button8 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(8))
button9 = tk.Button(master=frame3, text='', width=12, height=6, bg='white', relief=tk.RAISED,
                    command=lambda: button_click(9))

button_restart = tk.Button(master=frame4, text="Restart", width=11, height=3, relief=tk.RAISED,
                           command=lambda: restart_button())
button_game_restart = tk.Button(master=frame4, text="Game Restart", width=11, height=3, relief=tk.RAISED,
                                command=lambda: game_restart())
button_quit = tk.Button(master=frame4, text="Quit", width=11, height=3, relief=tk.RAISED, command=lambda: window.quit())

button_new_player = tk.Button(master=frame4, text="New Player", width=11, height=3, relief=tk.RAISED,
                              command=lambda: new_player())

a = 1
b = 0
c = 0
winner_X = 0
winner_O = 0
win_draw = 0
p1_name = ""
p2_name = ""
START = False


def Start():
    # noinspection PyGlobalUndefined
    global p1_name, p2_name, START, label2
    P1 = p1.get()
    P2 = p2.get()
    if not P1.split():
        text = "Enter Player 1 Name"
        turn.place(x=200, y=550)
        turn['fg'] = "red"
        turn['bg'] = '#1A2058'
        turn['text'] = text
    elif not P2.split():
        text = "Enter Player 2 Name"
        turn.place(x=200, y=550)
        turn['fg'] = "red"
        turn['bg'] = '#1A2058'
        turn['text'] = text
    elif not P1.split() and P2.split():
        text = "Enter Player 2 and Player 1 Name"
        turn.place(x=200, y=550)
        turn['fg'] = "red"
        turn['bg'] = '#1A2058'
        turn['text'] = text
    elif P1.split() == P2.split():
        text = "Enter Different Player Names"
        turn.place(x=180, y=550)
        turn['fg'] = "red"
        turn['bg'] = '#1A2058'
        turn['text'] = text
    else:
        p1_name = P1
        p2_name = P2
        label1 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p1_name, winner_X), font=("Arial", 12),
                          width=15)
        label12 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p2_name, winner_O), font=("Arial", 12),
                           width=15)
        label13 = tk.Label(master=frame2, text="Draws  \n{}".format(win_draw), font=("Arial", 12), width=15)
        label2 = tk.Label(master=frame1, text="{}'s Turn".format(p1_name), bg="sky blue", font=("Arial", 15), width=30,
                          height=3, relief=tk.SUNKEN)

        p1['font'] = ("Arial", 8, "bold")
        p2['font'] = ("Arial", 8, "bold")
        p1['state'] = tk.DISABLED
        p2['state'] = tk.DISABLED
        turn.destroy()
        p1.destroy()
        p2.destroy()
        START = True
        start.destroy()
        quit_button.destroy()
        button_quit.grid(row=0, column=3, padx=50, pady=10)
        button_game_restart.grid(row=0, column=1, padx=50, pady=10)
        button_restart.grid(row=0, column=0, padx=10, pady=10)
        button_new_player.grid(row=0, column=2, padx=10, pady=10)
        button9.grid(row=2, column=2, padx=5, pady=5)
        button8.grid(row=2, column=1, padx=5, pady=5)
        button7.grid(row=2, column=0, padx=5, pady=5)
        button6.grid(row=1, column=2, padx=5, pady=5)
        button5.grid(row=1, column=1, padx=5, pady=5)
        button4.grid(row=1, column=0, padx=5, pady=5)
        button3.grid(row=0, column=2, padx=5, pady=5)
        button2.grid(row=0, column=1, padx=5, pady=5)
        button1.grid(row=0, column=0, padx=5, pady=5)
        label2.grid(row=0, column=0, padx=0)
        label13.grid(row=0, column=1, padx=5)
        label12.grid(row=0, column=2, padx=5)
        label1.grid(row=0, column=0, padx=5)
        player1.destroy()
        player2.destroy()


start = tk.Button(window, text="START", bg="gray90", fg="green", font=("Ubuntu", 25, "bold"), command=Start)
start.place(x=150, y=410)
quit_button = tk.Button(window, text="QUIT", bg="gray90", fg="green", font=("Ubuntu", 25, "bold"),
                        command=lambda: window.quit())
quit_button.place(x=350, y=410)
turn = tk.Label(window, text="", bg='#1A2058', font=("Ubuntu", 15, "normal"))
turn.place(x=50, y=455)


def disable_button():
    button1['state'] = tk.DISABLED
    button2['state'] = tk.DISABLED
    button3['state'] = tk.DISABLED
    button4['state'] = tk.DISABLED
    button5['state'] = tk.DISABLED
    button6['state'] = tk.DISABLED
    button7['state'] = tk.DISABLED
    button8['state'] = tk.DISABLED
    button9['state'] = tk.DISABLED


def restart_button():
    global a, b, c
    a = 1
    b = 0
    c = 0
    # window.configure(bg='#1A2058')
    label2['bg'] = "sky blue"
    label2['text'] = "{}'s Turn".format(p1_name)
    button1['text'] = ''
    button1['bg'] = 'white'
    button2['text'] = ''
    button2['bg'] = 'white'
    button3['text'] = ''
    button3['bg'] = 'white'
    button4['text'] = ''
    button4['bg'] = 'white'
    button5['text'] = ''
    button5['bg'] = 'white'
    button6['text'] = ''
    button6['bg'] = 'white'
    button7['text'] = ''
    button7['bg'] = 'white'
    button8['text'] = ''
    button8['bg'] = 'white'
    button9['text'] = ''
    button9['bg'] = 'white'
    button1['state'] = tk.NORMAL
    button2['state'] = tk.NORMAL
    button3['state'] = tk.NORMAL
    button4['state'] = tk.NORMAL
    button5['state'] = tk.NORMAL
    button6['state'] = tk.NORMAL
    button7['state'] = tk.NORMAL
    button8['state'] = tk.NORMAL
    button9['state'] = tk.NORMAL


def game_restart():
    # noinspection PyGlobalUndefined
    global winner_X, winner_O, label1, label12, win_draw
    # window.configure(bg='#1A2058')
    restart_button()
    winner_X = 0
    winner_O = 0
    win_draw = 0
    label1 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p1_name, winner_X), font=("Arial", 12), width=15)
    label12 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p2_name, winner_O), font=("Arial", 12),
                       width=15)
    label13 = tk.Label(master=frame2, text="Draws \n{}".format(win_draw), font=("Arial", 12), width=15)
    label13.grid(row=0, column=1, padx=5)
    label12.grid(row=0, column=2, padx=5)
    label1.grid(row=0, column=0, padx=5)


def new_player():
    python = sys.executable
    os.execl(python, python, *sys.argv)


def button_click(x):
    # noinspection PyGlobalUndefined
    global a, b, c, winner_X, winner_O, win_draw, label1, label12, counter, label13
    button_restart['state'] = tk.DISABLED
    button_game_restart['state'] = tk.DISABLED
    button_new_player['state'] = tk.DISABLED

    # for player 1
    if x == 1 and a == 1 and button1['text'] == '':
        button1['text'] = "X"
        button1['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 2 and a == 1 and button2['text'] == '':
        button2['text'] = "X"
        button2['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 3 and a == 1 and button3['text'] == '':
        button3['text'] = "X"
        button3['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 4 and a == 1 and button4['text'] == '':
        button4['text'] = "X"
        button4['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 5 and a == 1 and button5['text'] == '':
        button5['text'] = "X"
        button5['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 6 and a == 1 and button6['text'] == '':
        button6['text'] = "X"
        button6['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 7 and a == 1 and button7['text'] == '':
        button7['text'] = "X"
        button7['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 8 and a == 1 and button8['text'] == '':
        button8['text'] = "X"
        button8['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    if x == 9 and a == 1 and button9['text'] == '':
        button9['text'] = "X"
        button9['bg'] = "sky blue"
        label2['bg'] = "#ED7913"
        label2['text'] = "{}'s Turn".format(p2_name)
        a = 0
        b += 1
    # for player 2
    if x == 1 and a == 0 and button1['text'] == '':
        button1['text'] = 'O'
        button1['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 2 and a == 0 and button2['text'] == '':
        button2['text'] = 'O'
        button2['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 3 and a == 0 and button3['text'] == '':
        button3['text'] = 'O'
        button3['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 4 and a == 0 and button4['text'] == '':
        button4['text'] = 'O'
        button4['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 5 and a == 0 and button5['text'] == '':
        button5['text'] = 'O'
        button5['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 6 and a == 0 and button6['text'] == '':
        button6['text'] = 'O'
        button6['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 7 and a == 0 and button7['text'] == '':
        button7['text'] = 'O'
        button7['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 8 and a == 0 and button8['text'] == '':
        button8['text'] = 'O'
        button8['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1
    if x == 9 and a == 0 and button9['text'] == '':
        button9['text'] = 'O'
        button9['bg'] = "#ED7913"
        label2['bg'] = "sky blue"
        label2['text'] = "{}'s Turn".format(p1_name)
        a = 1
        b += 1

    # checking winner
    if button1['text'] == 'X' and button2['text'] == 'X' and button3['text'] == 'X' or \
            button4['text'] == 'X' and button5['text'] == 'X' and button6['text'] == 'X' or \
            button7['text'] == 'X' and button8['text'] == 'X' and button9['text'] == 'X' or \
            button1['text'] == 'X' and button4['text'] == 'X' and button7['text'] == 'X' or \
            button2['text'] == 'X' and button5['text'] == 'X' and button8['text'] == 'X' or \
            button3['text'] == 'X' and button6['text'] == 'X' and button9['text'] == 'X' or \
            button1['text'] == 'X' and button5['text'] == 'X' and button9['text'] == 'X' or \
            button3['text'] == 'X' and button5['text'] == 'X' and button7['text'] == 'X':
        c = 1
        winner_X += 1
        disable_button()
        label2['bg'] = 'sky blue'
        label2['text'] = "Winner is {}".format(p1_name)
        # tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is X")
        label1 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p1_name, winner_X), font=("Arial", 12),
                          width=15)
        label12 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p2_name, winner_O), font=("Arial", 12),
                           width=15)
        label13 = tk.Label(master=frame2, text="Draws \n{}".format(win_draw), font=("Arial", 12), width=15)
        label13.grid(row=0, column=1, padx=5)
        label12.grid(row=0, column=2, padx=5)
        label1.grid(row=0, column=0, padx=5)
        button_restart['state'] = tk.NORMAL
        if winner_X + winner_O + win_draw >= counter:
            button_game_restart['state'] = tk.NORMAL
            button_new_player['state'] = tk.NORMAL
        if winner_X > winner_O and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p2_name))
        elif winner_O > winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p1_name))
        elif winner_O == winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "The game ended in a draw.")

    if button1['text'] == 'O' and button2['text'] == 'O' and button3['text'] == 'O' or \
            button4['text'] == 'O' and button5['text'] == 'O' and button6['text'] == 'O' or \
            button7['text'] == 'O' and button8['text'] == 'O' and button9['text'] == 'O' or \
            button1['text'] == 'O' and button4['text'] == 'O' and button7['text'] == 'O' or \
            button2['text'] == 'O' and button5['text'] == 'O' and button8['text'] == 'O' or \
            button3['text'] == 'O' and button6['text'] == 'O' and button9['text'] == 'O' or \
            button1['text'] == 'O' and button5['text'] == 'O' and button9['text'] == 'O' or \
            button3['text'] == 'O' and button5['text'] == 'O' and button7['text'] == 'O':

        c = 1
        winner_O += 1
        disable_button()
        label2['bg'] = '#ED7913'
        label2['text'] = "Winner is {}".format(p2_name)
        # tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is O")
        label1 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p1_name, winner_X), font=("Arial", 12),
                          width=15)
        label12 = tk.Label(master=frame2, text="Player {} Wins \n{}".format(p2_name, winner_O), font=("Arial", 12),
                           width=15)
        label13 = tk.Label(master=frame2, text="Draws \n{}".format(win_draw), font=("Arial", 12), width=15)
        label13.grid(row=0, column=1, padx=5)
        label12.grid(row=0, column=2, padx=5)
        label1.grid(row=0, column=0, padx=5)
        button_restart['state'] = tk.NORMAL
        if winner_X + winner_O + win_draw >= counter:
            button_game_restart['state'] = tk.NORMAL
            button_new_player['state'] = tk.NORMAL
        if winner_X > winner_O and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p2_name))
        elif winner_O > winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p1_name))
        elif winner_O == winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "The game ended in a draw.")

    elif b == 9:
        disable_button()
        c = 1
        label2['bg'] = "#399E5A"
        label2['text'] = "Match is Draw."
        button_restart['state'] = tk.NORMAL
        win_draw += 1
        label13 = tk.Label(master=frame2, text="Draws \n{}".format(win_draw), font=("Arial", 12), width=15)
        label13.grid(row=0, column=1, padx=5)
        if winner_X + winner_O + win_draw >= counter:
            button_game_restart['state'] = tk.NORMAL
            button_new_player['state'] = tk.NORMAL
        if winner_X + winner_O + win_draw >= counter:
            button_game_restart['state'] = tk.NORMAL
            button_new_player['state'] = tk.NORMAL
        if winner_X > winner_O and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p2_name))
        elif winner_O > winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "Winner is {}".format(p1_name))
        elif winner_O == winner_X and winner_X + winner_O + win_draw == counter:
            tkinter.messagebox.showinfo("Tic Tac Toe", "The game ended in a draw.")


window.mainloop()
