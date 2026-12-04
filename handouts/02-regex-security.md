# Regular expressions, with security examples

<!-- STUB. Target: one printed page. Hand out at cohort week 9 (CS50P week 7). -->

Regex describes the shape of text. It can't tell you whether that text is valid. Use regex to find the shape, then check the meaning in Python.

## The symbols you'll use most

<!-- TODO: table. ^ $ . \d \w \s [] [^] * + ? {n,m} () | \ and raw strings r"..." -->

## re.search, re.match, re.fullmatch

<!-- TODO: one line each, and which one to reach for. -->

## Security patterns

<!-- TODO: each with pattern, one match, one non-match, and its known limit.
- IPv4 address (shape only; see examples/week-07-regex)
- Domain name
- MD5, SHA-1, SHA-256 hashes
- Email address
- Log timestamp
-->

## Shape vs. validity

<!-- TODO: \d{1,3}(\.\d{1,3}){3} matches 999.999.999.999. Fix it in Python, or use the ipaddress module. -->

## Test your pattern

Build patterns one piece at a time and test each step at [regex101.com](https://regex101.com) with the Python flavor selected.
