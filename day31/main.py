from tkinter import *
import random
import pandas as pd
BACKGROUND_COLOR = "#B1DDC6"
import pandas
FRENCH_WORD={}
def buttons():
    global FRENCH_WORD,flip_timer
    window.after_cancel(flip_timer)
    FRENCH_WORD = random.choice(dictionary)
    card_front.itemconfig(img, image=cd_front)
    card_front.itemconfig(front_title_text,text="French",fill="black")
    card_front.itemconfig(front_text,text=f"{FRENCH_WORD['French']}",fill="black")
    flip_timer=window.after(3000,flip)
def flip():
    card_front.itemconfig(img,image=cd_back)
    card_front.itemconfig(front_title_text, text="English",fill="white")
    card_front.itemconfig(front_text, text=f"{FRENCH_WORD['English']}",fill="white")
def on_press():
    dictionary.remove(FRENCH_WORD)
    df=pandas.DataFrame(dictionary)
    print(df)
    df.to_csv("data/word_to_learn.csv", index=False)
    buttons()
# def on_pre():
#     df=pandas.DataFrame(columns=["French","English"])
#     new_df=pandas.DataFrame([FRENCH_WORD])
#     df=pd.concat([df,new_df],ignore_index=True)
#
#     buttons()
window=Tk()
window.title("Flashy")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)
flip_timer=window.after(3000,flip)
try:
    cont=pandas.read_csv("data/word_to_learn.csv")
except FileNotFoundError:
    file_cont = pandas.read_csv("data/french_words.csv")
    dictionary = file_cont.to_dict(orient="records")
else:
    dictionary=cont.to_dict(orient="records")
print(dictionary)
card_front=Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
cd_front=PhotoImage(file="./images/card_front.png")
cd_back=PhotoImage(file="./images/card_back.png")
img=card_front.create_image(400, 263, image=cd_front)
front_title_text=card_front.create_text(400, 150, text="Title", font=("Ariel", 40, "italic"))
front_text=card_front.create_text(400, 263, text="word", font=("Ariel", 60, "bold"))
card_front.grid(row=0, column=0, columnspan=2)
tick_button=PhotoImage(file="./images/right.png")
tick=Button(image=tick_button,highlightthickness=0,bg=BACKGROUND_COLOR,command=on_press)
tick.grid(row=1,column=0)
wrong_button=PhotoImage(file="./images/wrong.png")
wrong=Button(image=wrong_button,highlightthickness=0,bg=BACKGROUND_COLOR,command=buttons)
wrong.grid(row=1,column=1)
buttons()
window.mainloop()