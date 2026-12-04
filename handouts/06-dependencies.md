# Know what you're running

<!-- Hand out at cohort week 5 (CS50P week 4: Libraries). One printed page. -->

Every library you install is code someone else wrote, running with your permissions. This week is the week wehere we start using other people's code, so this week you start keeping track of it.

## You installed more than you think

Make a clean environment, install one library, and look:

    python -m venv .venv
    source .venv/bin/activate
    pip install requests
    pip freeze

You asked for one package and got several. The extras are dependencies of your dependency. You didn't choose them, but they run every time your code does.

## requirements.txt is a parts list

`requirements.txt` tells the next person, or your future self, what your code needs. Pin exact versions so everyone gets the same code:

    requests==2.32.3

An unpinned `requests` installs whatever version is newest that day, including one that may have changed or broken since you tested. Pinning is how you stave off lazy habits like "it worked on my machine".

## Check the parts for known problems

`pip-audit` compares what you've installed against public vulnerability databases:

    pip install pip-audit
    pip-audit -r requirements.txt

A clean result means no known issues today. It doesn't mean the code is safe, and it can change tomorrow. Run it again before you ship.

## Spell the name right

Attackers publish packages with names one typo away from popular ones, hoping you mistype. `reqeusts` is not `requests`. Before you install anything new, check the package page on pypi.org: the exact name, who publishes it, how recently it was updated, and how many people use it.

## The bigger picture

A full list of everything inside a piece of software, with versions, licenses, and where each part came from, is called a software bill of materials (SBOM). Organizations that buy software, including government agencies, increasingly ask for one. AI systems are getting the same treatment, with lists of the models and datasets they're built on. Your `requirements.txt` is the rudimentary version of that habit.

## Habits for this week

- Install only what you need, and know why you need it
- Pin versions in requirements.txt
- Check the name and publisher on pypi.org before installing something new
- Run pip-audit before you share your code