"""Check whether a string is an IPv4 address.

Live-coding example for CS50P week 7 (regular expressions).
The lesson: regex checks the shape of text, not whether it's valid.
"""

import ipaddress
import re


def looks_like_ipv4(s):
    """Return True if s has the shape of an IPv4 address.

    This matches 999.999.999.999, which is not a real address.
    """
    return re.fullmatch(r"\d{1,3}(\.\d{1,3}){3}", s) is not None


def is_ipv4(s):
    """Return True if s is a valid IPv4 address.

    Regex checks the shape, then Python checks each octet's range.
    """
    if not looks_like_ipv4(s):
        return False
    return all(0 <= int(part) <= 255 for part in s.split("."))


def is_ipv4_stdlib(s):
    """Return True if s is a valid IPv4 address, using the standard library.

    Check for a library before you write the code yourself.
    """
    try:
        ipaddress.IPv4Address(s)
    except ValueError:
        return False
    return True


def main():
    s = input("Address: ").strip()
    print(f"Looks like IPv4: {looks_like_ipv4(s)}")
    print(f"Is valid IPv4:   {is_ipv4(s)}")


if __name__ == "__main__":
    main()
