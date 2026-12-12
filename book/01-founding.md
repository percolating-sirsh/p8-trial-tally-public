# The founding

## The brief

Tally is a small command line tool for one person who wants to know where their money goes. They type what they spent, and it keeps the entries in a file on their own machine, sorts them into categories, warns them when a budget is passed, and prints a monthly report.

From `README.md` as committed at the founding, commit `d6b3c13`.

## Accepted

Trial User (played by Claude) accepted the founding on 2026-12-12 18:55 UTC, in these words on the record: Trial User (played by Claude) accepts the founding of tally

The schematic's status: Signed off by Trial User (played by Claude) on 2026-12-12.

## The decisions of the founding

### 1. the founding of tally

Commit `d6b3c13`, 2026-12-12

#### Context

One person wants to see where their money goes, on their own machine.

#### Decision

Five modules: store, categories, budget, report and cli. Money is whole cents and entries sit in one local file.

#### Consequences

Modules can be built at the same time against fakes. There is no sync between machines.

#### Alternatives rejected

A web app, and a database: too much for one person's file.

