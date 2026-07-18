from tkinter import *
import pandas
import random
import os
import googletrans

# os.system('cls' if os.name == 'nt' else 'clear')
BACKGROUND_COLOR = "#B1DDC6"

french_words = pandas.read_csv("./data/french_words.csv")
french_df = pandas.DataFrame.to_dict(french_words, orient="records")

flip_timer = None
current_card = {}


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(french_df)
    canvas.itemconfig(card_title, text="French", fill="black")
    canvas.itemconfig(card_word, text=current_card["French"], fill="black")
    canvas.itemconfig(card_image, image=front_image)
    flip_timer = window.after(5000, flip_card)
    french_df.remove(current_card)


def flip_card():
    canvas.itemconfig(card_title, text="English", fill="white")
    canvas.itemconfig(card_word, text=current_card["English"], fill="white")
    canvas.itemconfig(card_image, image=back_image)


window = Tk()
window.title("Flash Card App")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(5000, flip_card)  # Initial flip timer

canvas = Canvas(width=800, height=526, bg=BACKGROUND_COLOR, highlightthickness=0)
front_image = PhotoImage(file="./images/card_front.png")
back_image = PhotoImage(file="./images/card_back.png")
card_image = canvas.create_image(400, 263, image=front_image)
card_title = canvas.create_text(400, 150, text="", font=("Ariel", 40, "italic"))
card_word = canvas.create_text(400, 263, text="", font=("Ariel", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

wrong = PhotoImage(file="./images/wrong.png")
wrong_button = Button(image=wrong, highlightthickness=0, borderwidth=0, command=next_card)
wrong_button.grid(column=0, row=1)

right = PhotoImage(file="./images/right.png")
right_button = Button(image=right, highlightthickness=0, borderwidth=0, command=next_card)
right_button.grid(column=1, row=1)

next_card()

window.mainloop()

# from googletrans import Translator
#
# # Create a Translator object
# translator = Translator()
#
# # List of words to translate
# words = ['partie', 'histoire', 'chercher', 'seulement']
#
# # Translate each word from French to English
# for word in words:
#     translation = translator.translate(word, src='fr', dest='en')
#     print(f'The translation of "{word}" from French to English is "{translation.text}".')
