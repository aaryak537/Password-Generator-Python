# 🔐 Random Password Generator

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Project-Beginner-green?style=for-the-badge" alt="Beginner Project">
  <img src="https://img.shields.io/badge/Platform-Command%20Line-black?style=for-the-badge" alt="Command Line">
  <img src="https://img.shields.io/badge/Status-Active-success?style=for-the-badge" alt="Active">
</p>

<p align="center">
  A simple, customizable and interactive command-line application that generates random passwords using Python.
  <br>
  Create passwords with uppercase letters, lowercase letters, numbers and special characters!
</p>

---

## ✨ Features

- 🔠 **Uppercase Letters** – Include A–Z.
- 🔡 **Lowercase Letters** – Include a–z.
- 🔢 **Numbers** – Include digits from 0–9.
- 🔣 **Special Characters** – Include symbols such as @, #, $, % and more.
- 📏 **Custom Password Length** – Choose your desired password length.
- 💪 **Password Strength Checker** – Check whether your generated password is Weak, Medium or Strong.
- 🔄 **Generate Again** – Generate multiple passwords without restarting the program.
- ⚠️ **Input Validation** – Handles invalid inputs and prevents empty character selections.

## 🖥️ Preview

```text
========================================
       RANDOM PASSWORD GENERATOR
========================================

Enter password length: 12

Include uppercase letters? (y/n): y
Include lowercase letters? (y/n): y
Include numbers? (y/n): y
Include special characters? (y/n): y

----------------------------------------
Generated Password: K@8mP#2xL9$q
Password Strength: STRONG
----------------------------------------

Generate another password? (y/n):
```

*Example output for illustration.*

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Random Module | Random character selection |
| String Module | Character sets and symbols |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
Random-Password-Generator/
│
├── password_generator.py    # Main Python program
├── README.md                # Project documentation
├── requirements.txt         # Dependencies
└── .gitignore               # Ignored files
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/aaryak537/Password-Generator-Python.git
```

### 2. Navigate to the Project

```bash
cd Password-Generator-Python
```

### 3. Run the Program

```bash
python password_generator.py
```

**Note:** Make sure Python 3 is installed on your computer.

## ⚙️ How It Works

1. The user enters the desired password length.
2. The user chooses which character types to include.
3. Python creates a character pool based on the selected options.
4. Random characters are selected to generate the password.
5. The generated password is checked for basic strength characteristics.
6. The user can generate another password or exit the application.

## 🎯 Learning Objectives

This project demonstrates the practical use of:

- Python functions
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while` and `for`)
- String manipulation
- Built-in Python modules
- User input handling
- Exception handling
- Random character generation

## 🔮 Future Improvements

- [ ] Add a graphical user interface using Tkinter.
- [ ] Add secure password generation using Python's `secrets` module.
- [ ] Add a copy-to-clipboard option.
- [ ] Allow users to generate multiple passwords at once.
- [ ] Add an option to exclude similar characters.
- [ ] Add password history functionality.

## 🔒 Security Note

This project currently uses Python's `random` module for educational purposes.

**Important:** The `random` module is not designed for cryptographic security. Do not use this learning version to generate passwords for real accounts. A production version should use Python's `secrets` module instead.

## 🤝 Contributing

Contributions, suggestions and improvements are welcome!

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Submit a pull request.

## 👩‍💻 Author

**Aarya Kadam**

- GitHub: [@aaryak537](https://github.com/aaryak537)

---

<p align="center">
  ⭐ If you find this project useful, consider giving it a star!
  <br><br>
  <b>Made with ❤️ and Python</b>
</p>
