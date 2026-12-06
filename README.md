# Password Generator

A small Python script I made for my portfolio in the Introduction to Cyber Security course at the University of Oulu (2026). It generates strong random passwords.

## What it does

- Builds passwords from letters, digits and the symbols `!@#$%&*?`.
- Uses Python's `secrets` module, which is made for security. The normal `random` module is predictable and shouldn't be used for passwords.
- You choose the length, with a minimum of 8. Invalid input gives a length of 12.
- It shows three options so you can pick one.

## How to run

```
python password_generator.py
```

Example:

```
-- Password Generator --
How long should the password be? (min 8): 12

Here are some suggested passwords:
  1. ...
  2. ...
  3. ...
```

## Built with

- Python 3 (standard library only: `secrets`, `string`)
