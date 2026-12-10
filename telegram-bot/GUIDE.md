# Final project — your own Telegram bot

Your last task is a working Telegram bot. Every student gets **their own bot
topic** from [`TOPICS.md`](TOPICS.md), and every bot must use **everything we
learned**: functions, lists, sets, dicts, errors, files and recursion.

This guide takes you from zero to a working bot, step by step. A complete
example bot (a shopping list) is in [`example/`](example/) — read it, run it,
and copy its structure.

**Contents**

1. [Create the bot in Telegram](#1-create-the-bot-in-telegram)
2. [Create the project](#2-create-the-project)
3. [The first bot: an echo bot](#3-the-first-bot-an-echo-bot)
4. [Commands and their arguments](#4-commands-and-their-arguments)
5. [Who wrote? One dict for all users](#5-who-wrote-one-dict-for-all-users)
6. [Saving data in files](#6-saving-data-in-files)
7. [Errors: the bot must never crash](#7-errors-the-bot-must-never-crash)
8. [Buttons](#8-buttons)
9. [Asking a question and waiting for the answer](#9-asking-a-question-and-waiting-for-the-answer)
10. [How to organise the project](#10-how-to-organise-the-project)
11. [Testing without Telegram](#11-testing-without-telegram)
12. [Problems you will meet](#12-problems-you-will-meet)
13. [Requirements and grading](#13-requirements-and-grading)
14. [How to hand it in](#14-how-to-hand-it-in)

---

## 1. Create the bot in Telegram

Every bot is registered with another bot, **@BotFather**.

1. In Telegram, find **@BotFather** (it has a blue check mark) and press **Start**.
2. Send `/newbot`.
3. Send the bot's **name** — anything, e.g. `Bahrom's Vocabulary Trainer`.
4. Send the bot's **username** — latin letters, it must end with `bot`,
   e.g. `bahrom_vocab_bot`. If it is taken, try another one.
5. BotFather answers with a **token**, a line like

   ```
   7012345678:AAHk3x...long...letters
   ```

> **The token is a password.** Anyone who has it controls your bot. Never put
> it in your code, never send it in a group chat, never push it to GitHub.
> If it leaks, send `/revoke` to @BotFather to get a new one.

Optional, but nice: `/setdescription`, `/setuserpic` and `/setcommands` in
@BotFather. With `/setcommands` Telegram shows a menu of your commands, e.g.

```
add - add an item
list - show the list
help - what I can do
```

## 2. Create the project

In the terminal, in the folder where you keep your work:

```
uv init my_bot
cd my_bot
uv add pyTelegramBotAPI
uv add --dev pytest
```

Then create these files (in VS Code: right-click → *New File*):

| File | What goes in it |
| --- | --- |
| `token.txt` | only the token from BotFather, one line |
| `.gitignore` | the lines `token.txt`, `data/`, `__pycache__/`, `.venv/` |
| `logic.py` | the bot's brain: plain functions, no Telegram |
| `bot.py` | the Telegram part: handlers that call `logic.py` |
| `test_logic.py` | tests for `logic.py` |

You can delete the `main.py` that `uv init` made.

## 3. The first bot: an echo bot

Put this in `bot.py`:

```python
import telebot

with open("token.txt", encoding="utf-8") as f:
    token = f.read().strip()

bot = telebot.TeleBot(token)


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "Hello! Send me any text and I will repeat it.")


@bot.message_handler(content_types=["text"])
def echo(message):
    bot.reply_to(message, message.text)


print("The bot is running. Press Ctrl+C to stop it.")
bot.infinity_polling()
```

Run it:

```
uv run bot.py
```

Open your bot in Telegram (search for its username), press **Start**, and
write something. It answers! Stop it with **Ctrl+C** in the terminal.

What each part does:

- `telebot.TeleBot(token)` — connects to *your* bot.
- `@bot.message_handler(...)` written right above a function is a
  **decorator**. It tells the bot: *when such a message arrives, call this
  function*. You do not call these functions yourself — the bot does.
- `commands=["start"]` — the function runs for the message `/start`.
- `content_types=["text"]` — the function runs for any text.
- `message` — everything about the message that arrived (see below).
- `bot.reply_to(message, text)` — answers that message.
- `bot.infinity_polling()` — keeps asking Telegram for new messages, forever.
  The bot works **only while this program runs** on your computer.

**Order matters.** The bot checks the handlers from top to bottom and runs the
*first* one that fits. The "any text" handler must be the **last** one,
otherwise it swallows your commands too.

What is inside `message`:

| Code | Value |
| --- | --- |
| `message.text` | the text, e.g. `"/add milk"` |
| `message.chat.id` | a number for this chat — use it as the user's **key** |
| `message.from_user.first_name` | the user's first name, e.g. `"Bahrom"` |
| `message.from_user.username` | the `@username`, or `None` |

To send a message without replying to one: `bot.send_message(message.chat.id, "text")`.

## 4. Commands and their arguments

The user writes `/add green tea`. Your handler gets the whole text, so cut off
the command with `split`:

```python
def args_of(message):
    """'/add green tea' -> 'green tea';  '/add' -> ''."""
    parts = message.text.split(maxsplit=1)
    if len(parts) > 1:
        return parts[1]
    return ""
```

`split(maxsplit=1)` cuts only at the first space, so `green tea` stays
together. For several values, split again:

```python
# /mark math 5
subject, mark_text = args_of(message).split()   # ValueError if not exactly 2 words
mark = int(mark_text)                           # ValueError if not a number
```

Both lines can fail — that is what section 7 is for.

One handler can serve several commands: `commands=["help", "info"]`.

## 5. Who wrote? One dict for all users

Many people use your bot at the same time, and each must see **their own**
data. Keep it in a **dict** whose keys are chat ids:

```python
lists = {}   # chat id -> that user's list


def get_list(chat_id):
    if chat_id not in lists:
        lists[chat_id] = []
    return lists[chat_id]


@bot.message_handler(commands=["add"])
def add(message):
    items = get_list(message.chat.id)
    items.append(args_of(message))
    bot.reply_to(message, f"Added. You have {len(items)} items.")
```

A dict of lists, a dict of dicts, a dict of sets — all fine. For example a
grade book could be `{chat_id: {"math": [5, 4], "art": [5]}}`.

## 6. Saving data in files

A dict lives in memory: when you stop the bot, it is gone. To keep the data,
write it to a **file** after every change, and read it back when the bot starts.

The simplest way: one file per user in a `data/` folder, one item per line.

```python
import os

os.makedirs("data", exist_ok=True)       # create the folder once


def load_items(path):
    """Read the list from a file. No file yet -> empty list."""
    try:
        with open(path, encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        return []


def save_items(path, items):
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(item + "\n")
```

The path for a user is `f"data/{message.chat.id}.txt"`.

When a line holds several values, join them with a separator that cannot
appear inside them, for example `;`:

```python
# write:  f.write(f"{word};{translation}\n")
# read:
for line in f:
    word, translation = line.strip().split(";")
    vocab[word] = translation
```

Always pass `encoding="utf-8"` — otherwise Cyrillic letters and emoji break on
Windows.

Data that is the same for everybody (a list of quiz questions, a dictionary of
words, a menu) can be a file you write by hand and ship with the bot, e.g.
`questions.txt`.

## 7. Errors: the bot must never crash

Users type anything: `/add` with nothing, `/remove two`, `/mark math five`.
If a handler raises an error, that message gets no answer. Catch the errors and
answer with a **helpful message**:

```python
@bot.message_handler(commands=["remove"])
def remove(message):
    items = get_list(message.chat.id)
    try:
        index = int(args_of(message)) - 1
        gone = items.pop(index)
    except ValueError:
        bot.reply_to(message, "Write the item's number, for example: /remove 2")
    except IndexError:
        bot.reply_to(message, f"There is no such number. You have {len(items)} items.")
    else:
        bot.reply_to(message, f"Removed '{gone}'.")
```

Which error to expect:

| What the user did | Error |
| --- | --- |
| text where a number is needed: `int("two")` | `ValueError` |
| wrong number of words: `a, b = "x".split()` | `ValueError` |
| a number that is too big: `items[9]` | `IndexError` |
| a key that is not there: `vocab["zzz"]` | `KeyError` |
| dividing by zero | `ZeroDivisionError` |
| reading a file that does not exist yet | `FileNotFoundError` |

Your **own** checks can raise errors too, in `logic.py`:

```python
def add_mark(marks, mark):
    if mark < 1 or mark > 5:
        raise ValueError("a mark is from 1 to 5")
    marks.append(mark)
```

`bot.py` catches it and tells the user. Catch **specific** errors — never a
bare `except:`, it also hides your own bugs.

## 8. Buttons

A keyboard of buttons under the text field. A pressed button simply sends its
text, so you handle it like any text:

```python
from telebot import types


@bot.message_handler(commands=["menu"])
def menu(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("Add", "List")       # first row: two buttons
    keyboard.row("Help")              # second row: one button
    bot.send_message(message.chat.id, "Choose:", reply_markup=keyboard)


# the last handler
@bot.message_handler(content_types=["text"])
def buttons(message):
    if message.text == "Add":
        bot.reply_to(message, "What should I add? Write: /add milk")
    elif message.text == "List":
        show_list(message)
    else:
        bot.reply_to(message, "Type /menu")
```

To hide the keyboard: `reply_markup=types.ReplyKeyboardRemove()`.

## 9. Asking a question and waiting for the answer

Sometimes the bot asks something and the **next** message is the answer:

```python
ages = {}


@bot.message_handler(commands=["age"])
def ask_age(message):
    question = bot.send_message(message.chat.id, "How old are you?")
    bot.register_next_step_handler(question, save_age)


def save_age(message):          # no decorator: register_next_step_handler calls it
    try:
        age = int(message.text)
    except ValueError:
        question = bot.send_message(message.chat.id, "Please send a number, e.g. 17")
        bot.register_next_step_handler(question, save_age)   # ask again
        return
    ages[message.chat.id] = age
    bot.send_message(message.chat.id, f"Saved: {age}")
```

This is handy for quizzes and games: ask a question, check the answer in the
next step, ask the next question.

## 10. How to organise the project

Keep Telegram and the thinking **apart**:

- **`logic.py`** — plain functions: they take values and **return** values.
  No `bot`, no `message`, no `print`. All the lists, sets, dicts, recursion and
  file reading/writing live here.
- **`bot.py`** — short handlers: read the message → call a function from
  `logic.py` → save → reply. Here you catch the errors and talk to the user.

Why: `logic.py` can be tested in a second without Telegram (next section), and
a bug is easy to find — either the logic is wrong or the reply is.

A handler from the example, the whole pattern in one place:

```python
@bot.message_handler(commands=["add"])
def add(message):
    items = get_list(message.chat.id)                 # dict of users
    try:
        reply = logic.add_item(items, args_of(message))   # logic.py does the work
    except ValueError:                                # logic.py raised it
        reply = "Write what to add, for example: /add milk"
    else:
        logic.save_items(path_for(message.chat.id), items)   # file
    bot.reply_to(message, reply)
```

## 11. Testing without Telegram

In `test_logic.py`, call your functions and check the result with `assert`:

```python
import logic


def test_numbered():
    assert logic.numbered([]) == ""
    assert logic.numbered(["milk", "tea"]) == "1. milk\n2. tea\n"


def test_add_nothing_is_an_error():
    try:
        logic.add_item([], "   ")
    except ValueError:
        return
    assert False, "add_item should raise ValueError"
```

Run all tests:

```
uv run pytest
```

Test the normal case, the empty case (`[]`, `""`, no file) and a wrong input.

## 12. Problems you will meet

| What you see | Why | What to do |
| --- | --- | --- |
| `401 Unauthorized` | the token is wrong or has spaces/new lines | copy it again; use `.strip()` when reading |
| `409 Conflict: terminated by other getUpdates request` | the bot is running **twice** (two terminals, or a classmate has your token) | stop all copies, run one |
| the bot is silent for one command | the "any text" handler is above it, or the handler crashed | move the text handler to the bottom; look at the terminal for the error |
| the bot answers nobody | the program is not running | `uv run bot.py` and keep the terminal open |
| `No module named 'telebot'` | the library is not installed in this project | `uv add pyTelegramBotAPI`, then `uv run bot.py` |
| `Bad Request: message text is empty` | you sent `""` | check before sending: `text or "Nothing here yet."` |
| `Bad Request: message is too long` | a message longer than 4096 characters | send the first part, or split it |
| the data is gone after a restart | it was only in a dict | save to a file after every change (section 6) |
| strange letters instead of Cyrillic | the file was opened without `encoding="utf-8"` | add it to every `open` |

The bot runs only while your computer is on and `bot.py` is running. That is
fine for this project.

## 13. Requirements and grading

Your bot must:

- [ ] answer `/start` (a greeting) and `/help` (the list of commands);
- [ ] have **at least 5 more commands** that do what your topic says;
- [ ] keep each user's data separately — a **dict** keyed by `message.chat.id`;
- [ ] use **lists** and **dicts** for its data;
- [ ] use a **set** where it makes sense (unique items, "already seen",
      common items, `in` checks);
- [ ] have **at least one recursive function** that a command really uses —
      your topic says which;
- [ ] **save its data to files** and load it back after a restart; read the
      token from `token.txt`;
- [ ] **never crash** on wrong input — `try` / `except` with specific errors,
      and a helpful answer for the user;
- [ ] keep the logic in `logic.py` as functions that **return** values, and
      the Telegram part in `bot.py`;
- [ ] have `test_logic.py` with **at least 5 tests** that pass with `uv run pytest`.

| Part | Points |
| --- | --- |
| The bot works: `/start`, `/help` and all the topic's commands | 20 |
| Functions: logic in `logic.py`, short handlers, functions return values | 15 |
| Lists and dicts: data per user, sensible structure | 15 |
| Sets used where they belong | 10 |
| Errors: no wrong input crashes the bot, helpful answers | 15 |
| Files: data survives a restart, token in `token.txt` | 10 |
| Recursion: a real recursive function with a base case, used by a command | 10 |
| Tests: at least 5, all pass | 5 |
| **Total** | **100** |

At the defence you show the bot live in Telegram, restart it to show the data
is still there, type wrong input on purpose, and explain one function of your
choice — including the recursive one.

## 14. How to hand it in

1. Check that `token.txt` is in `.gitignore`. **Never** hand in your token.
2. Push the project to GitHub, or zip the folder **without** `token.txt`,
   `.venv/` and `data/`.
3. Write in `README.md`: your name, the bot's topic and username (`@..._bot`),
   and the list of commands.
4. Come to the defence with the bot ready to run on your laptop.
