# Final project — 30 bot topics

Each student builds **one** bot from this list. Read [`GUIDE.md`](GUIDE.md)
first: the requirements in its section 13 apply to every topic.

Every topic says what the bot does, its commands, and **where each course
topic goes** — lists, sets, dicts, errors, files and the recursive function.
The commands are the minimum; you may add more. You may rename the commands
or answer in Tajik, Russian or English.

Difficulty: ★ easier · ★★ medium · ★★★ harder (more parsing or a trickier
recursion).

| # | Bot | ★ | Recursion | Student |
| --- | --- | --- | --- | --- |
| 1 | Vocabulary trainer | ★★ | common prefix of two words | |
| 2 | Homework planner | ★ | count all tasks in a dict of lists | |
| 3 | Grade book | ★ | sum of a list | |
| 4 | Expense tracker | ★★ | the largest number in a list | |
| 5 | Python quiz | ★★ | best score | |
| 6 | Phone book | ★★ | binary search | |
| 7 | Fraction calculator | ★★ | greatest common divisor | |
| 8 | Savings planner | ★ | money growth by months | |
| 9 | Number facts | ★ | count and sum of digits | |
| 10 | Tower of Hanoi | ★★★ | the Hanoi solution | |
| 11 | Change in somoni | ★★★ | number of ways to pay | |
| 12 | Text compressor | ★★ | run-length encoding | |
| 13 | Spelling checker | ★★★ | edit distance | |
| 14 | Word games | ★ | palindrome and reverse | |
| 15 | Movie watchlist | ★ | search in a list | |
| 16 | School library | ★★ | count books by an author | |
| 17 | Recipe book | ★★ | flatten nested categories | |
| 18 | Football tournament | ★★ | number of matches | |
| 19 | Weather diary | ★ | the hottest day | |
| 20 | Habit tracker | ★★ | streak of days | |
| 21 | Step counter | ★ | training plan total | |
| 22 | Guess the number | ★★ | most guesses needed by halving | |
| 23 | Math trainer | ★★ | factorial and power | |
| 24 | Unit and base converter | ★★ | number in another base | |
| 25 | Class timetable | ★ | count lessons in nested data | |
| 26 | Birthday reminder | ★★ | count in a month | |
| 27 | Cyrillic ↔ Latin | ★ | transliterate a string | |
| 28 | Morse code | ★ | encode a string | |
| 29 | Roman numerals | ★★ | to Roman | |
| 30 | Number sequences | ★★ | Collatz and Fibonacci | |

---

## 1. Vocabulary trainer ★★

Learn English (or Russian) words: the user adds words, the bot quizzes them.

- **Commands:** `/add apple - себ`, `/quiz` (asks a random word; the next message is the answer), `/learned`, `/words`, `/stats`, `/delete apple`
- **Dicts:** word → translation; per user: word → number of right answers.
- **Lists:** the words not learned yet, to pick a random one (`random.choice`).
- **Sets:** learned words (3 right answers in a row → into the set).
- **Errors:** `/add` without ` - ` → `ValueError` on `split`; `/delete` of an unknown word → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `word;translation;right`.
- **Recursion:** `common_prefix(a, b)` → how many first letters match, used in the answer: *"almost! the first 3 letters are right"*.

## 2. Homework planner ★

Tasks by subject, with marking them done.

- **Commands:** `/add math page 45 ex 3`, `/list`, `/subject math`, `/done 2`, `/subjects`, `/clear`
- **Dicts:** subject → list of tasks.
- **Lists:** the tasks of one subject; `/list` numbers them.
- **Sets:** the subjects that have unfinished tasks; `/subjects` shows them.
- **Errors:** `/done two` → `ValueError`; `/done 9` → `IndexError`; `/subject xyz` → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `subject;task`.
- **Recursion:** `count_tasks(subjects)` — adds up `len()` of each list recursively (first subject + the rest) for *"you have 7 tasks"*.

## 3. Grade book ★

Marks by subject, averages, the best and worst subject.

- **Commands:** `/mark math 5`, `/marks math`, `/avg math`, `/report`, `/best`, `/worst`
- **Dicts:** subject → list of marks.
- **Lists:** the marks of a subject.
- **Sets:** all different marks the user ever got (`/report` shows "marks used: 3, 4, 5").
- **Errors:** a mark that is not a number → `ValueError`; a mark outside 2…5 → your own `raise ValueError`; `/avg` of an empty subject → `ZeroDivisionError` or `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `subject;5,4,5`.
- **Recursion:** `total(marks)` — the sum of a list, recursively; `/avg` uses it.

## 4. Expense tracker ★★

Spending in somoni by category, with a monthly limit.

- **Commands:** `/spend 25 food`, `/today`, `/category food`, `/categories`, `/top`, `/limit 1500`, `/left`
- **Dicts:** category → list of amounts.
- **Lists:** all amounts of a category; `/top` shows the 3 biggest (`sorted`).
- **Sets:** the categories used; `/categories` lists them.
- **Errors:** `/spend abc food` → `ValueError`; negative amounts → your own `raise ValueError`; `/category` unknown → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `category;amount`; the limit in `data/<chat_id>_limit.txt`.
- **Recursion:** `biggest(amounts)` — the largest number in a list, recursively, for *"your biggest purchase: 120 TJS"*.

## 5. Python quiz ★★

A quiz about our course, with points and a top table for all users.

- **Commands:** `/quiz` (asks a question with 4 buttons), `/score`, `/top`, `/reset`, `/topics`
- **Files:** `questions.txt` written by you (at least 15 questions), lines `question;a;b;c;d;right`; scores in `scores.txt`.
- **Dicts:** user name → score; question number → the question.
- **Lists:** the questions; the top table.
- **Sets:** the questions this user already answered, so they do not repeat.
- **Errors:** a broken line in `questions.txt` → `ValueError`, skip it; an answer that is not A–D → ask again.
- **Recursion:** `best(scores)` — the largest score in a list, recursively, for `/top`.

## 6. Phone book ★★

Contacts with search.

- **Commands:** `/add Ali 901234567`, `/find Ali`, `/search al` (by start of the name), `/delete Ali`, `/all`, `/count`
- **Dicts:** name → phone.
- **Lists:** the names, **kept sorted** (needed for the binary search).
- **Sets:** all phone numbers, so the same number is not saved twice.
- **Errors:** a phone with letters or not 9 digits → your own `raise ValueError`; `/delete` of an unknown name → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `name;phone`.
- **Recursion:** `binary_search(names, name, low, high)` — finds a name in the sorted list by halving it; `/find` uses it.

## 7. Fraction calculator ★★

Calculations with fractions, answers always simplified.

- **Commands:** `/add 1/2 1/3`, `/sub 3/4 1/4`, `/mul 2/3 3/5`, `/div 1/2 3/4`, `/simplify 12/18`, `/history`
- **Lists:** the user's last 10 calculations.
- **Dicts:** user → history; `"+" → function` (a dict whose values are functions).
- **Sets:** all denominators the user has used, shown in `/history`.
- **Errors:** `1/0` → `ZeroDivisionError`; `abc` → `ValueError`; a missing second fraction → `ValueError`.
- **Files:** `data/<chat_id>.txt`, one calculation per line.
- **Recursion:** `gcd(a, b)` — Euclid's algorithm (`gcd(b, a % b)`), used to simplify every answer.

## 8. Savings planner ★

A savings goal, deposits and a forecast.

- **Commands:** `/goal 5000`, `/save 300`, `/progress`, `/history`, `/forecast 12` (months, with 1% a month), `/months` (how long to the goal)
- **Dicts:** user → goal and list of deposits.
- **Lists:** the deposits.
- **Sets:** the months in which the user saved (e.g. `"2026-12"`), for *"you saved in 3 different months"*.
- **Errors:** amounts that are not numbers → `ValueError`; `/progress` with no goal yet → `KeyError`.
- **Files:** `data/<chat_id>.txt`, the goal on line 1, then `month;amount`.
- **Recursion:** `grow(amount, months)` — `grow(amount * 1.01, months - 1)` until `months == 0`; `/forecast` uses it.

## 9. Number facts ★

Send a number, get everything about it.

- **Commands:** `/info 360`, `/divisors 360`, `/prime 97`, `/fav 7` (add a favourite), `/favs`, `/history`
- **Lists:** the divisors.
- **Dicts:** a cache: number → its facts, so the bot does not compute twice.
- **Sets:** favourite numbers; `/favs` also shows which of them are prime.
- **Errors:** not a whole number → `ValueError`; numbers over 1 000 000 → your own `raise ValueError`.
- **Files:** favourites and history in `data/<chat_id>.txt`.
- **Recursion:** `count_digits(n)` and `sum_digits(n)` — `n // 10` each step; `/info` shows both.

## 10. Tower of Hanoi ★★★

The puzzle: move all discs from peg A to peg C, one at a time, never a big disc on a small one.

- **Commands:** `/solve 3` (all moves), `/count 10` (only the number), `/play 3` (the user moves: `A C`), `/state`, `/record`
- **Lists:** each peg is a list of discs; the moves are a list of pairs `("A", "C")`.
- **Dicts:** peg name → list (`{"A": [3, 2, 1], "B": [], "C": []}`); user → best result.
- **Sets:** the disc counts the user has solved.
- **Errors:** `/solve 50` (too many moves to send) → your own `raise ValueError`; an illegal move in `/play` → a message, not a crash; a wrong peg name → `KeyError`.
- **Files:** records in `data/<chat_id>.txt`.
- **Recursion:** `hanoi(n, start, middle, end, moves)` — the classic: move `n-1` away, move the big one, move `n-1` back.

## 11. Change in somoni ★★★

How to pay an amount with somoni notes and coins.

- **Commands:** `/change 87` (fewest notes), `/ways 20` (how many ways), `/notes` (the list), `/wallet 50 20 20 5`, `/pay 45` (can I pay from my wallet?)
- **Lists:** the nominals `[200, 100, 50, 20, 10, 5, 3, 1]`; the wallet.
- **Dicts:** nominal → how many of it in the answer (`{50: 1, 20: 1, 10: 1, 5: 1, 1: 2}`).
- **Sets:** the nominals the user has in the wallet.
- **Errors:** not a number or negative → `ValueError`; `/ways` over 100 → your own `raise ValueError` (too slow).
- **Files:** the wallet in `data/<chat_id>.txt`.
- **Recursion:** `ways(amount, nominals)` — use the first nominal or skip it: `ways(amount - n, nominals) + ways(amount, nominals[1:])`.

## 12. Text compressor ★★

Run-length encoding: `aaabccdddd` ↔ `a3b1c2d4`.

- **Commands:** `/zip aaabccdddd`, `/unzip a3b1c2d4`, `/stats` (how much shorter), `/history`, `/best`
- **Lists:** pairs `(letter, count)` while encoding.
- **Dicts:** letter → how many times in the text (for `/stats`).
- **Sets:** the different letters of the text.
- **Errors:** `/unzip a3b` (a letter without a number) → `ValueError`; an empty text → a message.
- **Files:** the history in `data/<chat_id>.txt`.
- **Recursion:** `encode(text)` — count the run at the start, then `encode` the rest; `decode` the same way.

## 13. Spelling checker ★★★

Finds words that are not in a dictionary and suggests the closest one.

- **Commands:** `/check i lik pyton`, `/add word` (to the user's own dictionary), `/mywords`, `/suggest pyton`, `/stats`
- **Files:** `words.txt` — at least 300 common words, written or collected by you; the user's own words in `data/<chat_id>.txt`.
- **Sets:** the dictionary (fast `in`); unknown words = `set(text_words) - dictionary`.
- **Dicts:** user → their mistakes and how often (`{"pyton": 3}`).
- **Lists:** the suggestions, sorted by distance.
- **Errors:** an empty `/check` → a message; a missing `words.txt` → `FileNotFoundError`, a clear message in the terminal.
- **Recursion:** `distance(a, b)` — edit distance (how many letters to change, add or delete); keep words short, or memoise with a dict.

## 14. Word games ★

Small games with words.

- **Commands:** `/pal level` (palindrome?), `/reverse salom`, `/anagram listen silent`, `/vowels kitob`, `/found` (palindromes found so far), `/score`
- **Dicts:** letter → count (for `/anagram`: two words are anagrams if the dicts are equal).
- **Lists:** the words the user sent.
- **Sets:** the palindromes the user has found — each counts once for the score.
- **Errors:** `/anagram` with one word → `ValueError` on unpacking; empty text → a message.
- **Files:** found palindromes and the score in `data/<chat_id>.txt`.
- **Recursion:** `is_palindrome(w)` — first == last and `is_palindrome(w[1:-1])`; `reverse(w)` — `reverse(w[1:]) + w[0]`.

## 15. Movie watchlist ★

Movies to watch, by genre.

- **Commands:** `/add Titanic drama`, `/watched Titanic`, `/towatch`, `/genre drama`, `/genres`, `/random`, `/find tit`
- **Dicts:** title → genre.
- **Lists:** to watch; watched.
- **Sets:** all genres; *"you have watched every genre except comedy"* — a set difference.
- **Errors:** `/watched` of a title not in the list → `ValueError` from `.remove` or `KeyError`; `/add` without a genre → `ValueError`.
- **Files:** `data/<chat_id>.txt`, lines `title;genre;watched`.
- **Recursion:** `find(titles, part)` — the titles containing `part`: check the first, then `find(titles[1:], part)`.

## 16. School library ★★

Books, who took them, and when they come back.

- **Commands:** `/add Shohnoma Firdavsi`, `/take Shohnoma`, `/return Shohnoma`, `/available`, `/author Firdavsi`, `/mybooks`
- **Dicts:** title → author; title → who has it (a chat id) — the library is **shared** by all users.
- **Lists:** the books a user has.
- **Sets:** available titles = all titles − taken titles.
- **Errors:** taking a book that is already taken → your own `raise ValueError`; an unknown title → `KeyError`.
- **Files:** `library.txt` (books) and `taken.txt` (who has what).
- **Recursion:** `count_by(author, books)` — how many books of this author, recursively over the list.

## 17. Recipe book ★★

Recipes in categories and sub-categories, and "what can I cook?".

- **Commands:** `/recipes`, `/recipe plov`, `/category soups`, `/have rice carrot meat onion`, `/cook` (what can I cook with what I have?), `/add`
- **Dicts:** nested — `{"main": {"rice": ["plov", "oshi palav"], "dough": ["manti"]}, "soups": {...}}`; recipe → set of ingredients.
- **Lists:** the recipes of a sub-category.
- **Sets:** the user's ingredients; a recipe is possible if its set `<=` the user's set; *"you need: carrot"* — a difference.
- **Errors:** an unknown recipe → `KeyError`; a broken line in the file → `ValueError`, skip it.
- **Files:** `recipes.txt` written by you (at least 10 recipes), the user's products in `data/<chat_id>.txt`.
- **Recursion:** `all_recipes(category)` — goes into nested dicts and lists and returns one flat list of every recipe.

## 18. Football tournament ★★

A league table from match results.

- **Commands:** `/result Istiqlol 2 Ravshan 1`, `/table`, `/team Istiqlol`, `/teams`, `/matches`, `/left` (games not played yet)
- **Dicts:** team → `{"points": 0, "scored": 0, "missed": 0, "played": 0}`.
- **Lists:** all results; the table, sorted by points then goal difference.
- **Sets:** the teams; the pairs already played (`("A", "B")`) — to find the games left.
- **Errors:** a score that is not a number → `ValueError`; a team playing itself → your own `raise ValueError`.
- **Files:** `results.txt`, one match per line (the tournament is shared).
- **Recursion:** `matches(n)` — how many games for `n` teams if everyone plays everyone once: `matches(n - 1) + (n - 1)`.

## 19. Weather diary ★

The user writes down the weather every day.

- **Commands:** `/log 23 sunny`, `/week`, `/hottest`, `/coldest`, `/avg`, `/types`, `/day 2026-12-10`
- **Dicts:** date → `(temperature, type)`.
- **Lists:** the temperatures of the last 7 days.
- **Sets:** the weather types seen (`sunny`, `rain`, `snow` …).
- **Errors:** a temperature that is not a number → `ValueError`; a day with no entry → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `date;temperature;type` (`datetime.date.today()` gives the date).
- **Recursion:** `hottest(days)` — the maximum of a list recursively, returns the day and its temperature.

## 20. Habit tracker ★★

Daily habits and streaks.

- **Commands:** `/habit read`, `/done read`, `/streak read`, `/habits`, `/today` (what is still not done today), `/delete read`
- **Dicts:** habit → **set** of dates when it was done.
- **Lists:** the habits, in the order they were added.
- **Sets:** the dates (a date counts once even if `/done` is sent twice); today's undone habits.
- **Errors:** `/done` for an unknown habit → `KeyError`; an empty name → `ValueError`.
- **Files:** `data/<chat_id>.txt`, lines `habit;2026-12-08,2026-12-09`.
- **Recursion:** `streak(dates, day)` — if `day` is in the set: `1 + streak(dates, day - timedelta(days=1))`, else `0` (`from datetime import date, timedelta`).

## 21. Step counter ★

Daily steps, a goal and a training plan.

- **Commands:** `/steps 8200`, `/week`, `/goal 10000`, `/best`, `/plan 6000 500 14` (start, add per day, days), `/total`
- **Lists:** steps per day.
- **Dicts:** user → `{"goal": ..., "days": {...}}`.
- **Sets:** the days the goal was reached.
- **Errors:** steps that are not a number or negative → `ValueError`; `/plan` with missing numbers → `ValueError`.
- **Files:** `data/<chat_id>.txt`, lines `date;steps`, the goal on the first line.
- **Recursion:** `plan_total(start, step, days)` — `start + plan_total(start + step, step, days - 1)`; `/plan` shows the total steps of the plan.

## 22. Guess the number ★★

Two games: the user guesses the bot's number, or the bot guesses the user's.

- **Commands:** `/new` (bot thinks of 1…100), then numbers as guesses, `/giveup`, `/botguess` (the user thinks, the bot asks: `bigger` / `smaller` / `yes`), `/top`, `/stats`
- **Dicts:** user → the secret number and the number of tries; user name → best result.
- **Lists:** the guesses of the current game.
- **Sets:** the numbers already tried — *"you already tried 50"*.
- **Errors:** a guess that is not a number → `ValueError`; a guess with no game started → `KeyError`.
- **Files:** `top.txt` — the best results of all players.
- **Recursion:** `max_tries(n)` — how many guesses the bot needs at most for `1…n` when it always asks the middle: `1 + max_tries(n // 2)`, base `n == 0`. The bot says *"I will need at most 7 tries"*, then guesses the middle of what is left after each `bigger`/`smaller`.

## 23. Math trainer ★★

Random exercises and a score.

- **Commands:** `/task` (an exercise; the next message is the answer), `/level 1|2|3`, `/score`, `/mistakes`, `/top`
- **Lists:** the user's mistakes, to repeat them.
- **Dicts:** level → which operations; user → score.
- **Sets:** the kinds of exercises the user has solved (`+`, `*`, `!`, `^` …).
- **Errors:** an answer that is not a number → `ValueError`, ask again; an unknown level → `KeyError`.
- **Files:** scores and mistakes in `data/<chat_id>.txt`.
- **Recursion:** `factorial(n)` and `power(a, n)` — level 3 asks `5!` and `2^7`, and the bot checks with these functions.

## 24. Unit and base converter ★★

Converts units, and numbers between bases.

- **Commands:** `/convert 5 km m`, `/convert 30 c f`, `/units`, `/base 255 2`, `/base 255 16`, `/history`
- **Dicts:** `(from, to)` → factor (`("km", "m"): 1000`); digit → letter for base 16.
- **Lists:** the history.
- **Sets:** the known units; *"I know: cm, m, km, g, kg …"*.
- **Errors:** an unknown unit → `KeyError`; not a number → `ValueError`; base outside 2…16 → your own `raise ValueError`.
- **Files:** the history in `data/<chat_id>.txt`.
- **Recursion:** `to_base(n, base)` — `to_base(n // base, base) + digit(n % base)`, base case `n < base`.

## 25. Class timetable ★

The lesson timetable for a week.

- **Commands:** `/today`, `/day monday`, `/add monday 3 math`, `/subject math` (when do I have it?), `/free` (days with fewer than 4 lessons), `/week`
- **Dicts:** nested — day → `{lesson number: subject}`.
- **Lists:** the lessons of a day, in order.
- **Sets:** all subjects of the week; the days that have a given subject.
- **Errors:** an unknown day → `KeyError`; a lesson number that is not a number or outside 1…8 → `ValueError`.
- **Files:** `data/<chat_id>.txt`, lines `day;number;subject`.
- **Recursion:** `count_lessons(days)` — counts the lessons in the nested dict recursively, for *"this week: 28 lessons"*.

## 26. Birthday reminder ★★

Friends' birthdays.

- **Commands:** `/add Ali 17.05`, `/next` (the next birthday from today), `/month 5`, `/all`, `/delete Ali`, `/today`
- **Dicts:** name → `(day, month)`.
- **Lists:** the birthdays sorted by date in the year.
- **Sets:** the months that have a birthday — `/month` says *"no birthdays in March"* quickly.
- **Errors:** `17.13` or `abc` → `ValueError` (check day and month yourself); an unknown name → `KeyError`.
- **Files:** `data/<chat_id>.txt`, lines `name;day;month`.
- **Recursion:** `count_in_month(birthdays, month)` — over the list, recursively.

## 27. Cyrillic ↔ Latin ★

Tajik text from Cyrillic to Latin letters and back.

- **Commands:** `/lat салом дӯстон`, `/cyr salom dūston`, `/table`, `/unknown` (letters it could not convert), `/history`
- **Dicts:** Cyrillic letter → Latin letter(s), and the reverse dict for `/cyr`.
- **Lists:** the history.
- **Sets:** the characters that were not in the dict — collected for `/unknown`.
- **Errors:** an empty text → a message; a missing letter → `KeyError` caught, the letter is kept as it is.
- **Files:** the table in `alphabet.txt` (written by you), history in `data/<chat_id>.txt`.
- **Recursion:** `translit(text, table)` — convert `text[0]`, then `translit(text[1:], table)`.

## 28. Morse code ★

Text to Morse and back.

- **Commands:** `/morse sos help`, `/text ... --- ...`, `/alphabet`, `/learn a` (shows one letter), `/quiz`, `/history`
- **Dicts:** letter → code, and code → letter.
- **Lists:** the codes of one word; the history.
- **Sets:** characters that have no Morse code (they are skipped and listed).
- **Errors:** an unknown code in `/text` → `KeyError`, show it as `?`; an empty message → a message.
- **Files:** the alphabet in `morse.txt`, history in `data/<chat_id>.txt`.
- **Recursion:** `encode(text)` — code of the first letter + `encode(text[1:])`.

## 29. Roman numerals ★★

Arabic ↔ Roman numbers.

- **Commands:** `/roman 1994`, `/arabic MCMXCIV`, `/year` (this year in Roman), `/quiz`, `/history`, `/rules`
- **Dicts:** `"M": 1000, "CM": 900, …`.
- **Lists:** the pairs in order from big to small.
- **Sets:** the valid Roman letters — `set("IVXLCDM")` — to reject bad input fast.
- **Errors:** a number outside 1…3999 → your own `raise ValueError`; letters that are not Roman → `ValueError`.
- **Files:** the history in `data/<chat_id>.txt`.
- **Recursion:** `to_roman(n)` — the biggest value that fits, its letters, then `to_roman(n - value)`.

## 30. Number sequences ★★

Famous sequences, step by step.

- **Commands:** `/collatz 27` (steps to reach 1), `/fib 30`, `/fiblist 10`, `/triangle 10`, `/record` (the longest Collatz found by anyone), `/seen`
- **Dicts:** a memo for Fibonacci: `n → fib(n)` (makes `/fib 30` instant); the record holder.
- **Lists:** the Collatz path; the first `n` Fibonacci numbers.
- **Sets:** the numbers the user has tried.
- **Errors:** not a whole number, or `n < 1` → `ValueError`; `/fib 1000` → your own limit.
- **Files:** `record.txt` (shared), the user's numbers in `data/<chat_id>.txt`.
- **Recursion:** `collatz_steps(n)` — base `n == 1` gives `0`; otherwise `1 + collatz_steps(next)`, where `next` is `n // 2` for an even `n` and `3 * n + 1` for an odd one. Also `fib(n)` with the memo dict.
