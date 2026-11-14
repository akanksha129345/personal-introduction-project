# Personal Introduction Program

## 1. Project Overview
The Personal Introduction Program is a beginner-friendly Python application. It asks the user for their name, age, favorite hobby, and city, then displays a friendly, personalized welcome message.

### Goals and Objectives
- Practice Python `input()` and `print()`.
- Store user answers in variables.
- Use f-strings to display personalized information.
- Convert and validate age input.
- Learn how to organize and document a small Python project.

## 2. Requirements
- Python 3.8 or newer
- A code editor such as Visual Studio Code (optional)

## 3. Project Structure
```text
personal-introduction-project/
├── README.md
├── personal_intro.py
├── requirements.txt
└── screenshot.png
```

## 4. Setup and Run Instructions

### Windows
1. Install Python from https://www.python.org/downloads/.
2. During installation, select **Add Python to PATH**.
3. Download or clone this repository.
4. Open the project folder in Command Prompt or VS Code.
5. Check Python:
   ```bash
   py --version
   ```
6. Run the program:
   ```bash
   py personal_intro.py
   ```

### macOS / Linux
1. Install Python 3 from https://www.python.org/downloads/ or your system package manager.
2. Open Terminal and move into the project folder.
3. Check Python:
   ```bash
   python3 --version
   ```
4. Run:
   ```bash
   python3 personal_intro.py
   ```

No third-party packages are needed.

## 5. How the Program Works
1. `print()` displays the program heading.
2. `input()` asks the user four questions.
3. Variables (`name`, `age_text`, `hobby`, and `city`) store the answers.
4. A `while` loop checks that age contains digits only.
5. `int()` converts the age from text to an integer.
6. f-strings insert the user's answers into the welcome message.

## 6. Algorithm
1. Start.
2. Display the title.
3. Read name, age, hobby, and city.
4. If age is not a whole-number value, ask again.
5. Convert age to an integer.
6. Display the personalized welcome message.
7. Stop.

## 7. Testing Evidence

| Test | Input | Expected result |
|---|---|---|
| Normal input | Alex, 21, Coding, Pune | Welcome message shows all four answers |
| Age entered as text | twenty-one | Program asks for age again |
| Age entered as a number | 21 | Program accepts and displays 21 |
| Age entered as negative | -2 | Program asks for age again |

### Sample Output
```text
===================================
       PERSONAL INTRODUCTION
===================================
What is your name? Alex
How old are you? 21
What is your favorite hobby? Coding
Which city do you live in? Pune

-----------------------------------
🎉 Welcome, Alex! 🎉
You are 21 years old.
You enjoy Coding.
You live in Pune.
Nice to meet you. Have a wonderful day!
-----------------------------------
```

`screenshot.png` in this repository is a sample terminal-style screenshot showing the expected successful run. Run the program on your own computer and replace it with your own screenshot for final submission if your instructor requires proof from your machine.

## 8. What I Learned
- How to take input from a user using `input()`.
- How to store information in variables.
- How to display output using `print()`.
- How to use f-strings.
- How to convert text to an integer with `int()`.
- How to validate input using a `while` loop and `isdigit()`.
- How to write comments and a README file.

## 9. Conclusion
This project demonstrates the basic building blocks of Python through a simple interactive program. It can be extended by asking more questions or adding features such as favorite food, course, or career goal.

## 10. GitHub Submission
1. Create a new GitHub repository named `personal-introduction-project`.
2. Upload `README.md`, `personal_intro.py`, `requirements.txt`, and `screenshot.png`.
3. Check that all four files appear in the repository.
4. Open `README.md` on GitHub to verify that the instructions and sample output display correctly.
