# GTN – Guess The Number

GTN is a number guessing game written in Python. It started out as a small beginner project, but over time I kept adding new features and experimenting with different parts of Python.

You can choose between six difficulty levels, keep track of your statistics, unlock achievements and save your progress so you don't lose it.

The main goal of the game is to guess the number before you run out of attempts.

## Features

- **6 Difficulty Levels** – Choose between Very Easy, Easy, Medium, Hard, Very Hard and Impossible. Each difficulty has its own number range and attempt limit.
- **Statistics** – Track your wins, losses, win rate, W/L ratio, current streak and highest streak.
- **Achievements** – Unlock achievements by reaching certain milestones, such as winning your first game or getting a 5-win streak.
- **Save System** – Save your progress locally and continue playing another time.
- **ANSI Colors** – Different colors for menus, messages and difficulty levels.
- **Settings** – Change the difficulty whenever you want.
- **Debug Menu** – A few extra commands for testing and development.

## Getting Started

You'll only need Python 3 installed. No external libraries or packages are required.

Clone the repository:

```bash
git clone https://github.com/Samus26-bit/GTN-Guess-the-number/
```

Move into the project directory:

```bash
cd GTN
```

Start the game:

```bash
python main.py
```

On some systems, you might need to use `python3 main.py` instead.

## Difficulty Levels

There are six difficulties to choose from, ranging from Very Easy to Impossible.

The higher the difficulty, the larger the number range and the fewer attempts you get. Some difficulties are designed to be more forgiving, while others leave very little room for mistakes.

## Achievements

There are currently four achievements to unlock:

- **First Win** – Win your first game.
- **Win 10 Games** – Reach 10 wins.
- **Win 50 Games** – Reach 50 wins.
- **5 Win Streak** – Win five games in a row.

This feature was only recently added, so there are currently just four achievements. More might be added in future updates.

## Saving Your Progress

GTN has a local save system that stores your progress in `save_file.txt`.

It keeps track of your statistics, selected difficulty and unlocked achievements, so you don't have to start from scratch every time.

You can save your progress through the Save option in the main menu.

## Project Structure

```text
GTN/
│
├── main.py
├── save_file.txt
├── HOW_AI_WAS_USED.md
└── README.md
```

`save_file.txt` is created when you save your progress for the first time.

## What's Next?

**Current version: Release 1.0**

GTN is still a work in progress. There are a few things I'd like to improve as I continue learning Python.

Some ideas for future updates:

- Clean up and refactor the existing code.
- Improve the save system.
- Add more achievements.
- Expand the statistics.
- Add more gameplay features.
- Eventually experiment with object-oriented programming.

These are just a few ideas for now. I'll probably come up with more things I'd like to add along the way.

## About

GTN is a personal project I started to improve my Python skills and get more comfortable with programming.

I didn't start this project with the intention of creating anything particularly serious. It was mainly a way to learn new things, experiment with different features and slowly turn a simple guessing game into something bigger.


**Language:** Python  
**Version:** 1.0

