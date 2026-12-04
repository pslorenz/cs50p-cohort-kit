# Contributing

Corrections, clearer explanations, and new security-themed examples are welcome. Open an issue first for anything bigger than a typo, so we can agree on scope before you write it.

## The one hard rule: no solutions

Do not submit solutions, partial solutions, or hints specific enough to stand in for a solution, for any CS50P problem set or the final project. That includes code that solves a problem set under a different name. Pull requests that contain them get closed, and the commit gets scrubbed from history.

This rule protects learners. CS50 audits submissions, and a learner whose work matches something posted here can lose their certificate. If you're unsure whether an example is too close to a problem set, assume it is and ask in an issue.

## What belongs here

Live-coding examples are parallel problems. They teach the same concept as that week's problem set using a different, security-flavored task. For instance, a password policy checker teaches conditionals.

Handouts are one page when printed. If it runs longer, split it.

Write in plain language for someone who started programming last month. Explain jargon the first time you use it.

## Code

Examples run on Python 3.12 or later and use the standard library unless the example is about a library. Every example has a pytest file next to it. Run `pytest examples` before you open a pull request.

Never commit secrets. Examples that call an API read keys from the environment, and `.env` is in `.gitignore` for a reason.

## Licensing your contribution

By contributing, you agree that your contribution is licensed under CC BY-NC-SA 4.0, the same license as the rest of the repo. If your contribution adapts CS50 material, say so at the top of the file and link to the source.
