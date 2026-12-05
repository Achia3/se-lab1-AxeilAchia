

# SE Lab 1 - Software Engineering

## About Me
- **Name:** Axeil Achia M. Escabal
- **Section:** BSCS-DS 3A 
- **Course Goal:** Learn proper software engineering workflows—like clean version control, structured debugging, and collaborative development—so I can build reliable applications beyond quick solo prototypes.

## Project Idea
- **App Name:** StudySync Cavite 
- **Concept:** A lightweight web-based campus study-spot and computer lab availability tracker with peer study-group matching.
- **Who It Helps:** College students at UPHSD Molino who waste time looking for open seats, working outlets, or study partners between classes.

## Setup
git --version
git version 2.46.0.windows.1
python --version
Python 3.11.7
code --version
1.146.0

## Reflection

1. **What did the AI get right, and what did it get wrong or leave out?**
   The AI correctly wrote the core average calculation (`sum(grades) / len(grades)`) and even included an empty-list check to return `0`. However, it left out input validation for non-numeric values or `None` inputs, and it didn't automatically write unit tests to verify edge cases like negative or decimal grades.

2. **Why should you write tests before trusting AI-generated code?**
   AI-generated code often looks right on the surface while hiding subtle edge-case bugs, like crashing on empty lists or unexpected data types. Writing your own tests first forces you to define the exact expected behavior and gives you an objective way to verify that the code works before relying on it.

3. **Why does it matter that your commits show your real name and email?**
   Git commit metadata links every code change to a specific contributor, which maintains accountability and builds an authentic track record of your work on GitHub. In both academic labs and team software projects, accurate author info ensures you get proper credit for your contributions and helps teammates know who to ask when reviewing or debugging changes.
