<div align="center">

# 🐍 Apna College — Python Full Course Codes

**A complete, well-organized collection of lecture codes, practice questions, and mini-projects from the Apna College Python Playlist by Shradha Khapra.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Lectures](https://img.shields.io/badge/Lectures-9-success?style=for-the-badge)](#playlist-syllabus)
[![Mini Projects](https://img.shields.io/badge/Mini%20Projects-2%2B-orange?style=for-the-badge)](#mini-projects)
[![Playlist](https://img.shields.io/badge/YouTube-Apna%20College-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/playlist?list=PLGjplNEQ1it8-0CmoljS5yeV-GlKSUEt0)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](#license)

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#playlist-syllabus">Syllabus</a> •
  <a href="#repository-structure">Structure</a> •
  <a href="#mini-projects">Mini Projects</a> •
  <a href="#how-to-run">How to Run</a> •
  <a href="#contributing">Contributing</a> •
  <a href="#acknowledgments">Acknowledgments</a>
</p>

</div>

---

## Overview

This repository contains all Python programs written while following the **[Python Language Full Course](https://www.youtube.com/playlist?list=PLGjplNEQ1it8-0CmoljS5yeV-GlKSUEt0)** playlist on **Apna College** by **Shradha Khapra**.

Everything is organized lecture-by-lecture — from foundational concepts like variables and data types all the way to Object-Oriented Programming (OOP) — making it easy to revise concepts, revisit practice problems, or follow along with the videos.

---

## Playlist Syllabus

| # | Lecture | Key Topics Covered | Folder |
| :-: | :--- | :--- | :---: |
| **01** | **Variables & Data Types** | Python setup, `print()`, character set, keywords, variables, identifiers, data types (`int`, `float`, `str`, `bool`, `None`), comments, operators, type conversion vs. type casting, `input()` | [`01_Variables_and_Data_Types`](./01_Variables_and_Data_Types) |
| **02** | **Strings & Conditional Statements** | String creation, indexing, concatenation, length, slicing, string methods (`endswith`, `capitalize`, `replace`, `find`, `count`), `if` / `elif` / `else`, nested conditionals | [`02_Strings_and_Conditionals`](./02_Strings_and_Conditionals) |
| **03** | **Lists & Tuples** | Mutable lists vs. strings, list slicing & indexing, list methods (`append`, `sort`, `reverse`, `insert`, `remove`, `pop`), immutable tuples, tuple methods (`index`, `count`) | [`03_Lists_and_Tuples`](./03_Lists_and_Tuples) |
| **04** | **Dictionary & Sets** | Key-value pairs, nested dictionaries, dict methods (`keys`, `values`, `items`, `get`, `update`), unique unordered sets, set methods (`add`, `remove`, `clear`, `pop`), `union()` & `intersection()` | [`04_Dictionary_and_Sets`](./04_Dictionary_and_Sets) |
| **05** | **Loops in Python** | `while` loops, `for` loops, iterating over sequences & dicts, `range()`, `break` & `continue`, tables, sums & factorial programs | [`05_Loops`](./05_Loops) |
| **06** | **Functions & Recursion** | Function definition & calls, parameters & arguments, default arguments, `return`, recursion, base cases (factorial, sum of natural numbers, list traversal) | [`06_Functions_and_Recursion`](./06_Functions_and_Recursion) |
| **07** | **File Input / Output (I/O)** | `open()`, file modes (`r`, `w`, `a`, `r+`, `w+`, `a+`), `read()` / `readline()` / `readlines()`, writing & appending, `with` context manager, deleting files with `os` | [`07_File_IO`](./07_File_IO) |
| **08** | **OOPs — Part 1** | Classes & objects, `__init__` constructor, class vs. instance attributes, methods, static methods, Abstraction, Encapsulation | [`08_OOPs_Part_1`](./08_OOPs_Part_1) |
| **09** | **OOPs — Part 2** | Inheritance (single, multi-level, multiple), `super()`, Polymorphism (operator overloading, method overriding), `@classmethod`, `@property` | [`09_OOPs_Part_2`](./09_OOPs_Part_2) |

> **Tip:** Update the `Status` or add a column (e.g., `✅ Done` / `⏳ In Progress`) as you push each lecture's code.

---

## Repository Structure

```text
apna-college-python/
├── 01_Variables_and_Data_Types/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 02_Strings_and_Conditionals/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 03_Lists_and_Tuples/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 04_Dictionary_and_Sets/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 05_Loops/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 06_Functions_and_Recursion/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 07_File_IO/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 08_OOPs_Part_1/
│   ├── lecture_code.py
│   └── practice_questions.py
├── 09_OOPs_Part_2/
│   ├── lecture_code.py
│   └── practice_questions.py
├── Mini_Projects/
│   ├── calculator.py
│   └── guess_the_number.py
└── README.md
```

---

## Mini Projects

Hands-on beginner projects built while practicing concepts from the playlist:

| Project | Concepts Used | File |
| :--- | :--- | :---: |
| **Calculator** | Operators, user input, conditional statements | [`calculator.py`](./Mini_Projects/calculator.py) |
| **Guess the Number** | Loops, conditionals, random number logic | [`guess_the_number.py`](./Mini_Projects/guess_the_number.py) |

<details>
<summary><strong>📌 Sample Practice Highlights</strong></summary>

- **Lecture 1:** Sum of two numbers, area of a square, average of two floats, comparison checks
- **Lecture 2:** Odd/even checker, greatest of three numbers, multiple of 7 check
- **Lecture 3:** Store favorite movies in a list, palindrome check using list copy & reverse
- **Lecture 4:** Dictionary word meanings, subject marks storage, counting unique classrooms with sets
- **Lecture 5:** Multiplication tables, linear search in a tuple, sum of first `n` numbers, factorial calculation
- **Lecture 6:** Recursive factorial, sum of first `n` natural numbers, printing list elements recursively
- **Lecture 7:** Search and replace words in a file, finding the line number of a target word
- **Lecture 8–9:** Real-world class modeling, banking account simulation, operator overloading & inheritance exercises

</details>

---

## How to Run

### Prerequisites

- [Python 3.x](https://www.python.org/downloads/) installed on your system
- A code editor such as [VS Code](https://code.visualstudio.com/) (recommended)

### Clone & Execute

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo-name>.git

# 2. Navigate into the project folder
cd <your-repo-name>

# 3. Verify Python is installed
python --version

# 4. Run any lecture script or mini-project
python 01_Variables_and_Data_Types/lecture_code.py
```

---

## Contributing

Suggestions, cleaner solutions, and additional practice problems are always welcome!

1. Fork this repository
2. Create a new branch (`git checkout -b feature/add-practice-problem`)
3. Commit your changes (`git commit -m "Add Lecture 5 practice solution"`)
4. Push to the branch (`git push origin feature/add-practice-problem`)
5. Open a Pull Request

---

## Acknowledgments

- **[Apna College](https://www.youtube.com/@ApnaCollegeOfficial)** & **Shradha Khapra** for creating and sharing the free [Python Language Full Course Playlist](https://www.youtube.com/playlist?list=PLGjplNEQ1it8-0CmoljS5yeV-GlKSUEt0).

---

## License

This repository is intended for educational and personal learning purposes and is available under the [MIT License](./LICENSE).

<div align="center">

<sub>If this repository helped you learn Python, consider giving it a ⭐!</sub>

</div>
