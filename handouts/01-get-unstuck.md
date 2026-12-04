# How to get unstuck

Everyone gets stuck, including people who have programmed for over twenty years (that's me). The difference is that they know what to do next.

## Read the error from the bottom up

A traceback looks like a wall of red. Read it backward. The last line tells you what went wrong, and the lines above it tell you where.

    Traceback (most recent call last):
      File "/workspaces/12345/ports/ports.py", line 9, in <module>
        main()
      File "/workspaces/12345/ports/ports.py", line 5, in main
        port = int(input("Port: "))
               ^^^^^^^^^^^^^^^^^^^^
    ValueError: invalid literal for int() with base 10: 'https'

Bottom line: `ValueError`. Python tried to turn `'https'` into a whole number and couldn't. One line up: it happened on line 5, in `main`. Now you know which line to look at and what went wrong there. An error message is information, not calling you out for something.

## Read check50's output closely

When check50 says your output is wrong but it looks right, compare the expected and actual output character by character.

    :( input of 22 yields output of SSH
        expected "SSH", not "SSH "

The only difference is a space at the end. check50 checks exact output, so spaces, capital letters, punctuation, and blank lines all count. Fix the issue and try again.

## Ask a good question

Post in #help with three things:

1. **What you're trying to do.** "I'm trying to convert the user's input to a number."
2. **The exact error,** pasted as text, not a screenshot.
3. **What you already tried.** "I printed the input and it shows 'https'."

Never post your solution code. Post the error and a few lines around it. A clear question usually gets an answer within the hour, and writing one often solves the problem before you hit send.

## Use the CS50 Duck well

The Duck is the only AI tool CS50 allows for problem sets. Use it the way you'd use a patient tutor.

Good: "What does `invalid literal for int()` mean?"
Good: "Why would my function print the right answer but fail the test?"
Not allowed: "Write the code for this problem."

## The 30-minute rule

If you've been stuck for 30 minutes without learning anything new, stop and ask. Being stuck is part of the learning process. Being stuck alone for three days isn't fun, and that's why this cohort exists.