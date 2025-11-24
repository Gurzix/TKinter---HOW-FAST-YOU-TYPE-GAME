import random
from tkinter import *
import requests
import customtkinter

correct_answers = 0
nr_of_words=0
sec = 60


def get_word():
    headers = {
    "X-Api-Key": "fvIZ1DSQF2ceZvjhGC6FLQ==G6DGryiOWCGh4xvN"
    }
    res = requests.get('https://api.api-ninjas.com/v1/randomword', headers=headers).json()
    print(res)
    return res['word'][0].lower()

word = get_word()

def summary():
    entry_label.place(y=5000)
    type_word.place(y=5000)

    global nr_of_words, correct_answers
    wrong_answers = nr_of_words - correct_answers
    your_score = correct_answers - wrong_answers
    emoji_label.place(x=340, y=400)
    summary_text.place(x=230, y=500)
    if your_score > 15:
        emoji_label.config(image=emoji_img)
        summary_text.config(text=f" Great! You've got " + str(your_score) + " points", anchor='center')
    elif your_score >= 10:
        emoji_label.config(image=emoji2_img)
        summary_text.config(text=f" Not bad! You've got " + str(your_score) + " points", anchor='center')
    elif your_score < 10:
        emoji_label.config(image=emoji3_img)
        summary_text.config(text=f" Poor! You've got only " + str(your_score) + " point(s)", anchor="center")
    my_button.place(x=300, y=30)




def timer():
   global sec
   if sec > 0:
       sec -= 1
       timer_label.config(text=sec)
       timer_label.after(1000, timer)
       if sec < 40:
           timer_label.config(fg='yellow2')
       if sec < 15:
           timer_label.config(fg='red')

   else:
       type_word.config(state=DISABLED)
       label_word.config(text='')
       label_random_word.config(text='')
       summary()

def reset():
    global sec, nr_of_words, correct_answers
    sec = 60
    correct_answers = 0
    nr_of_words = 0
    timer_label.config(text=sec)
    score_label.config(text="0 / 0")
    entry_label.place(x=140, y=400)
    type_word.place(x=200, y=480)
    type_word.config(state='normal')
    summary_text.config(text="")
    summary_text.place(x=230, y=5290)
    emoji_label.place(x=300, y=1600)
    my_button.place(x=300, y=1000)
    label_word.config(text='WORD')
    label_random_word.config(text=f'{word}')

    timer()


def show(event=None):
    global word, correct_answers, nr_of_words
    if type_word.get().lower() == word:
        correct_answers += 1
    nr_of_words += 1
    score_label.config(text=f'{correct_answers} / {nr_of_words}')
    type_word.delete(0, END)
    word= get_word()
    label_random_word.config(text = f"{word}")
    if sec == 60:
        timer()



window=Tk()
window.geometry("800x600")
window.resizable(width=0, height=0)

window.title("How Fast Can You Type?!")
window.config(bg='powder blue', padx=10, pady=20)

img = PhotoImage(file="typing-board.png")
label_image = Label(window, image=img, bg='powder blue')
label_image.place(x=243, y=100)

label_word = Label(window, text="WORD: ", bg='powder blue', fg='grey21', font=('Castellar',30,'bold'))
label_word.place(x=230, y=10)

label_random_word = Label(text=f"{word}",anchor='center', bg='powder blue', fg='DarkOrange1',font=('Castellar',30,'bold'))
label_random_word.place(x=350, y=10)

timer_text = Label(text="TIMER", bg='powder blue', fg='grey21')
timer_text.place(x=50, y=180)
timer_label = Label(text="60", bg='powder blue', fg='sea green', font=('arial', 50))
timer_label.place(x=50, y=220)


score_text=Label(text="SCORE", bg='powder blue', justify="center")
score_text.place(x=590, y=180)
score_label = Label(text="0 / 0", bg='powder blue', fg='grey21', font=('arial', 40))
score_label.place(x=573, y=220)


entry_label = Label(window, text="⬇ TYPE WORD AND CLICK ENTER TO START ⬇ ", bg='powder blue', fg='grey21', font=('cooper black', 20, 'italic bold'), pady=20,justify="center")
entry_label.place(x=140, y=400)

type_word = Entry(width=20,  highlightthickness=0, borderwidth=0, justify="center", font=('Castellar', 25, 'bold'))
type_word.focus()
type_word.place(x=200, y=480)

type_word.bind('<Return>', show)

emoji_img = PhotoImage(file="happy-face.png")
emoji2_img = PhotoImage(file="neutral.png")
emoji3_img = PhotoImage(file="sad.png")
emoji_label = Label(window, bg='powder blue', highlightthickness=0, borderwidth=0)
emoji_label.place(x=340, y=4540)

summary_text = Label(window, bg='powder blue', highlightthickness=0, borderwidth=0, font=('cooper black', 20, 'italic bold'))
summary_text.place(x=230, y=5203)


my_button = customtkinter.CTkButton(window, text='PLAY AGAIN', command=reset, fg_color='green',height=40, text_color='white', font=('Castellar', 20, 'bold'))
my_button.place(x=300, y=1000)



window.mainloop()