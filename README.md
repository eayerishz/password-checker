## What the program does?

| File | What it does |
|---|---|
| `checker.py` | A program that asks for a password, prints `rating:` as `weak`, `medium`, and `strong`, and prints `reason:` for each line what's missing, printing `too short`, `missing uppercase`, `missing lowercase`, `missing digit`, `missing symbol`. | 
| `CHECKS.md` | Every check: input, expected output, and what I got. That is written based on the rules of the week, the run of `checker.py` output written before and after the code. |
| `account.py` | An account creation code, it is given and not fixed. Setting the new password as `7sunset`, and pressing Enter prints `Account created.`, while `sunset7` prints `Rejected: sunset7 has no digit.`. It is an insecure on purpose: see "Find the insecure thing". |

## How to run it?

Set the terminal to `Git Bash` so every command works as written.

Only Python 3.12 is needed:

```
$ py -3.12 -m venv .venv
$ source .venv/Scripts/activate
$ python --version
Python 3.12.0
```

To run `checker.py`, use this command:

```
$ python checker.py
```

Type a password when it asks. Never type a password you really use. Make one up. The first line printed is the `rating:`, followed by one `reason:` line for each thing that's missing.

Example output:

```
rating: medium
reason: missing uppercase
reason: missing digit
```

To run `account.py`, use this command:

```
$ python account.py
```


## Step 3 (Length)

**Which of your rows pass at 7 characters and which at 8? That edge is where this line breaks**


Answer: `Sunse7!` (7 characters) is weak, while `Sunset7!` and  ` Sunset7` with one space in front (8 characters) are medium. The line breaks there because the condition is `< 8` and `7` is fewer than `8`, but `8` isn't. With `<= 8`, both `8` character rows would have failed.


## Step 4 (First Function)

**Before you go on, say what your function returns for an empty password, and which line returns it.**


Answer: The empty password returns the `has_uppercase` to false, the line that returns is the `return False`. The length is less than 8 making it true so it prints `rating: weak` and `reason: too short`. The `has_uppercase()` returns false, but the code has a condition where `if not has_uppercase()` will make it true and prints `reason: missing uppercase`.


## Step 5 (Three Other Functions)
**Notice what isalnum says about a space.**


Answer: Putting space, the `.isalnum` is a false. It is because symbol is anything that isn't a letter or a digit, so a space is a symbol. A space has a character so I made it `not c.isalnum()` for it to read it as a symbol.


## Length or types?

**Which matters more, and which rule in your checker agrees?**


Answer: The password's character length matters more than the password's types. NIST requires a minimum length of 15 characters for a password, or at least 8 when it is used as part of multi-factor authentication, and it says a mix of character types like uppercase, lowercase, digits and symbols must not be required. My rule 2 agrees with NIST, because my checker rates a password `strong` when it has 14 characters or more.


## Find the insecure thing

Someone wrote this for a sign-up page. Every password must have a digit in it:

```python
def has_digit(password):
    for char in password:
        if char.isdigit():
            return True
        else:
            return False

password = input("New password: ")
if has_digit(password) == False:
    print("Rejected: " + password + " has no digit.")
else:
    print("Account created.")
```

1. What does it print for `7sunset`, for `sunset7`, and when you just press Enter? Work it out first, then run it. Say which ones surprised you.

   Answer: The `7sunset` prints `Account created.` and for `sunset7` it prints `Rejected: sunset7 has no digit.`. When I just press Enter, it prints `Account created.`. The `sunset7` and pressing Enter surprised me, because the `sunset7` is rejected even though it has a digit, and an empty password is accepted which has nothing.

2. One line makes `sunset7` come out wrong. Which line, and why?
   
   Answer: The line `return False` under `else:` makes `sunset7` come out wrong. The first character, `s`, is not a digit, so the function returns `False` right away and the loop ends. It never looks at the other characters, so the `7` at the end is never checked.

3. Pressing Enter creates an account with no password. What does `has_digit` return then, and why does that get past the `if`?

   Answer: For an empty password the loop never runs, so the function reaches its end without `return` and gives back none. Since it is an empty password making `if has_digit(password) == False:` still false. It is because none is not equal to false. The  `if` is skipped because the condition it has is not true, so the `else` prints `Account created.` 

4. The rejected message has a problem of its own. If this program's output were saved to a log file, who could read what?

   Answer: The rejected message has the password that was typed. Anyone who can read the log file could read the rejected passwords.

5. Write the two `CHECKS.md` rows that would have caught questions 2 and 3. Expected is what it should print, not what it does print.
   | Program | Input | Expected | Got |
   |---|---|---|---|
   | account.py | `sunset7` | `Account created.` | `Rejected: sunset7 has no digit.` |
   | account.py | `(just press Enter)` | `Rejected: password has no digit.` | `Account created.` |

## Limitations

* The `checker.py` only checks the character and types based on the rule. It can't tell a common typed passwords. `Sunsetroadways7!` is long enough to be rated strong on length alone. A password of 12 or 13 characters with at least three of the four types is also rated strong, such as `Sunsetroad7!`. Both have the same weakness of having common words, then a digit and a symbol at the end. The attacker would guess it early because of the pattern.

## AI Use

* Claude - It explained concepts, gave hints, reviewed my code, my checks, guided me step by step, and helped organize my notes into this README. 

* Google - Search. I looked up the commands and steps for opening a pull request on Github. 

* ChatGPT - Translation. It helped me translate words I didn't understand to my own language, so I could follow the instructions and explanations better.

* Code and checked by me - It did not write my code. I wrote `checker.py` myself. I used and read the links on the week's stuck area.