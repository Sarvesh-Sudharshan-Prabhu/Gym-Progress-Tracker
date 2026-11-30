# Gym Progress Tracker

A Python program that allows users to log workouts and track their progress.

## The Problem

It can be difficult to remember previous workouts. This program helps users keep track of their exercises, weights, sets, reps, and personal records.

## How It Works

The program collects workout information from the user and saves it to a CSV file. Users can view previous workouts and their highest recorded weight for each exercise.

![System Diagram](architecture.png)

## Tech Stack

- Python 3
- csv, os, math, datetime
- CSV file storage
- VS Code
- Git and GitHub

## Setup

Install Python 3 and Git.

```bash
git clone https://github.com/Sarvesh-Sudharshan-Prabhu/Gym-Progress-Tracker.git
cd Gym-Progress-Tracker
python main.py
```

No additional libraries are required.

## Example

Input:

```text
Enter your choice: 1
Enter exercise name: Bench Press
Enter weight in lbs: 50
Enter number of sets: 3
Enter number of reps: 10
```

Select option 4 to view personal records.

Personal records output:

```text
Exercise: Bench Press
Personal Record: 50.0 lbs
```

## Roadmap

- [x] Create interactive menu
- [x] Collect workout information
- [x] Save workouts to CSV
- [x] Display workout history
- [x] Add input validation
- [x] Add and merge personal records feature
- [x] Create system diagram
- [x] Record demo video
- [ ] Future improvement: progress graphs

## Demo

[Video Walkthrough](https://drive.google.com/file/d/1XYh9oJuexGTpZyNu6dQazlh1HYcnX7W0/view?usp=sharing)