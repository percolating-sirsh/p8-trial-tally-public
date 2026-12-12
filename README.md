# tally

Tally is a small command line tool for one person who wants to know where their money goes. They type what they spent, and it keeps the entries in a file on their own machine, sorts them into categories, warns them when a budget is passed, and prints a monthly report.

Settings: the P8 Build defaults.

A P8 Build project.

- `p8 board` lists the cards. `p8 claim <card> --agent <you>` takes one and prints what it says: what to do, its rule and what closes it.
- `.p8/schematic.json` is the source: modules, arrows and the cards on the board.
- `.p8/skills/` holds the rules agents follow.
- `tally/<module>/interface.py` is a contract. `tally/<module>/_impl/` is what one agent builds.
- A built module owns `tally/<module>/_impl/` and `tests/<module>/`, and nothing else. A card names the modules it works on.
- Every `interface.py` and every `test_contract.py` belongs to the module `contracts`, so a builder cannot change its own contract.

Order of work: fill in the contracts and the arrows, write the fakes, then let agents claim cards.

Run it: `TALLY_HOME=<folder with budgets.json> python3 -m tally.app add 2026-01-02 12.50 food lunch`
