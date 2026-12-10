"""The Telegram side of the shopping-list bot.

Every handler is short: it reads the message, calls a function from logic.py,
saves the data, and replies. Run it with:  uv run bot.py
"""

import os

import telebot

import logic


def read_token(path="token.txt"):
    """The token lives in its own file, so it never ends up in the code."""
    try:
        with open(path, encoding="utf-8") as f:
            return f.read().strip()
    except FileNotFoundError:
        print("No token.txt found. Put your bot token from @BotFather into it.")
        raise SystemExit(1)


bot = telebot.TeleBot(read_token())
os.makedirs(logic.DATA_DIR, exist_ok=True)

lists = {}  # chat id -> that user's list of items


def path_for(chat_id):
    return f"{logic.DATA_DIR}/{chat_id}.txt"


def get_list(chat_id):
    """The user's list: from memory, or loaded from their file the first time."""
    if chat_id not in lists:
        lists[chat_id] = logic.load_items(path_for(chat_id))
    return lists[chat_id]


def args_of(message):
    """'/add green tea' -> 'green tea';  '/add' -> ''."""
    parts = message.text.split(maxsplit=1)
    if len(parts) > 1:
        return parts[1]
    return ""


HELP = """I keep your shopping list.

/add milk - add an item
/list - show the list
/remove 2 - remove item number 2
/have tea bread - which of these are already on the list
/letters - how many items start with each letter
/clear - empty the list"""


@bot.message_handler(commands=["start"])
def start(message):
    name = message.from_user.first_name
    bot.reply_to(message, f"Hi, {name}!\n\n{HELP}")


@bot.message_handler(commands=["help"])
def help_command(message):
    bot.reply_to(message, HELP)


@bot.message_handler(commands=["add"])
def add(message):
    items = get_list(message.chat.id)
    try:
        reply = logic.add_item(items, args_of(message))
    except ValueError:
        reply = "Write what to add, for example: /add milk"
    else:
        logic.save_items(path_for(message.chat.id), items)
    bot.reply_to(message, reply)


@bot.message_handler(commands=["list"])
def show_list(message):
    items = get_list(message.chat.id)
    if items:
        bot.reply_to(message, logic.numbered(items))
    else:
        bot.reply_to(message, "The list is empty. Add something: /add milk")


@bot.message_handler(commands=["remove"])
def remove(message):
    items = get_list(message.chat.id)
    try:
        gone = logic.remove_item(items, args_of(message))
    except ValueError:
        bot.reply_to(message, "Write the item's number, for example: /remove 2")
    except IndexError:
        bot.reply_to(message, f"There is no such number. The list has {len(items)} items.")
    else:
        logic.save_items(path_for(message.chat.id), items)
        bot.reply_to(message, f"Removed '{gone}'.")


@bot.message_handler(commands=["have"])
def have(message):
    items = get_list(message.chat.id)
    wanted = args_of(message).lower().split()
    found = logic.already_have(items, wanted)
    if found:
        bot.reply_to(message, "Already on the list: " + ", ".join(found))
    else:
        bot.reply_to(message, "None of them is on the list.")


@bot.message_handler(commands=["letters"])
def letters(message):
    counts = logic.count_by_letter(get_list(message.chat.id))
    lines = []
    for letter in sorted(counts):
        lines.append(f"{letter}: {counts[letter]}")
    bot.reply_to(message, "\n".join(lines) or "The list is empty.")


@bot.message_handler(commands=["clear"])
def clear(message):
    items = get_list(message.chat.id)
    items.clear()
    logic.save_items(path_for(message.chat.id), items)
    bot.reply_to(message, "The list is empty now.")


# Must stay LAST: it catches every text the handlers above did not take.
@bot.message_handler(content_types=["text"])
def anything_else(message):
    bot.reply_to(message, "I don't understand that. Type /help.")


if __name__ == "__main__":
    print("The bot is running. Press Ctrl+C to stop it.")
    bot.infinity_polling()
