Flashcard Application in Python (Using Classes)

A simple command-line flashcard application built in Python using **Object-Oriented Programming (OOP)**. Each flashcard stores a word and its meaning, and the app lets users keep adding flashcards interactively before printing them all out.
📖 About

A flashcard is a card with information on both sides, commonly used as a memory aid — typically a question or word on one side and the answer or meaning on the other. This project models that concept using a Python class, where each flashcard object holds a **word** and its **meaning**.

✨ Features

- Create flashcards by entering a word and its meaning
- Add multiple flashcards in a single session
- Clean, readable display of all saved flashcards using a custom string representation
- Simple, beginner-friendly use of classes, `__init__()`, and `__str__()`

🛠️ Concepts Used

- Python **classes** and **objects**
- `__init__()` constructor to initialize object attributes
- `__str__()` method for custom string representation
- Lists to store multiple objects
- `while` loop for repeated user input

 📂 Approach

1. Take the word and its meaning as input from the user.
2. Create a class named `flashcard`, using `__init__()` to assign values for `word` and `meaning`.
3. Use `__str__()` to return a formatted string containing the word and its meaning.
4. Store each flashcard object in a list named `flash`.
5. Use a `while` loop to let the user keep adding flashcards.
6. Print all stored flashcards at the end.

 ▶️ How to Run

1. Make sure Python 3 is installed on your system.
2. Save the code in a file, e.g. `flashcard.py`.
3. Run it from the terminal:

   bash
   python flashcard.py
   

4. Follow the prompts:
   - Enter a word
   - Enter its meaning
   - Enter `0` to add another flashcard, or any other value to stop and view your saved flashcards
 📌 Example Session


welcome to flashcard application
enter the name you want to add to flashcard : Ephemeral
enter the meaning of the word : Lasting for a very short time
enter 0 , if you want to add another flashcard : 0
enter the name you want to add to flashcard : Ubiquitous
enter the meaning of the word : Present, appearing, or found everywhere
enter 0 , if you want to add another flashcard : 1

Your flashcards
> Ephemeral ( Lasting for a very short time )
> Ubiquitous ( Present, appearing, or found everywhere )


 ⏱️ Complexity

- **Time Complexity:** O(n) — where n is the number of flashcards added
- **Space Complexity:** O(n) — for storing n flashcard objects in the list

 🚀 Possible Improvements

- Add an option to quiz the user (show word, hide meaning, check answer)
- Save/load flashcards to/from a file (JSON or CSV) for persistence
- Add categories/tags for flashcards
- Build a GUI or web interface (e.g., using Tkinter, Flask, or Streamlit)
- Add input validation for the `option` prompt to avoid crashes on non-numeric input

 📄 License

This project is open for learning and personal use. Feel free to modify and extend it.
