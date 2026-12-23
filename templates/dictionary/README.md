# Dictionary template — three views of one vocabulary, and a checker anyone can run

This is the bare template of the dictionary TT keeps for itself: three small files that hold one vocabulary from
three sides, and one script that checks the entry format. It ships empty but for examples. Copy the folder,
replace the examples with your own terms, run the checker, and compare the digest with the last accepted version.

## The one rule

A term is **Confirmed** only when its owner has stated its meaning plainly, in their own words, and that statement is
on the entry. Until then it is **Unresolved**: a meaning someone inferred, written down so it can be checked, never
promoted by habit. The checker refuses a Confirmed term that has no owner statement.

## The three files

| file | what it holds | what every entry must carry |
|---|---|---|
| `HUMAN.md` | the words people use, as they use them | `owner` (the statement, as said) for a Confirmed term |
| `FORMAL.md` | the words a tool or a rule gives a fixed meaning to | `where` (what executes the meaning) |
| `MATH.md` | the words with a number or a test behind them | `measure` (how it is counted or tested) |

All three share one line grammar, so one checker reads them all:

```
- **term** (aka: alias, alias) [Confirmed] — one-line meaning
  - owner: the owner's own words, as said
  - crosswalk: other-term — how the two differ
```

The separator after the status is an em dash (—). A line that looks like an entry and does not parse is an error,
not a warning: a dictionary with one unreadable entry is a dictionary you cannot trust.

## Look-alikes

Two terms can share an outward shape (the same act, the same first letters, the same sound) and mean different things
underneath. The template calls those a **look-alike pair** and keeps them apart with a `crosswalk` field on each side
that names the other and says how they differ. The automatic check groups nonempty stems by the first five letters left after lowercasing and
removing everything outside a–z. It checks that each grouped term has a crosswalk. Read the links
yourself to check that they point to the right terms and explain the difference. For example,
handoff and dropoff have different stems and still deserve a crosswalk.

## The checker

```
python3 check_dictionary.py            # checks HUMAN.md, FORMAL.md and MATH.md beside it
python3 check_dictionary.py --digest   # one short digest of the whole dictionary
python3 check_dictionary.py --lookup "hand-off"
python3 check_dictionary.py --only optional/TT-COLLECTED.md
python3 check_dictionary.py --selftest
python3 -m unittest -v test_dictionary.py
```

The checker reads UTF-8. Start entries at the left margin with `- **` and indent field bullets
at least two spaces. Use one line per field. Other prose falls outside the checks. Empty files
are allowed. The checker rejects empty terms, empty meanings, empty aliases and repeated field
keys. It checks for an owner statement on a confirmed entry. The owner decides whether it is true.

`--lookup` matches a whole name or alias without regard to case. It validates all selected files
first. The JSON result includes the status, fields, line and file label (H, F, M or X1 for the first
extra file). A lookup can return an Unresolved entry. Field values can contain private material.
Keep results local until reviewed. A miss or validation failure exits 1 with a diagnostic on
standard error and no result on standard output. Invalid command syntax exits 2.

**Digest change.** Recheck both copies with this version before comparing. The previous digest
skipped aliases and fields. Version 2 includes the file label, exact parsed term, aliases,
status, meaning and every parsed field, including owner, where, measure and crosswalk.
Entry order, alias order, field order, line numbers and surrounding prose have no effect.
The order of extra files determines their labels. This short fingerprint helps spot changes.
Use a file diff to inspect them. A match alone cannot establish authorship or accuracy.

`EXPECTED-OUTPUT.txt` beside this file is what the checker prints on this template as shipped. Run it and compare.

## The optional layer

`optional/TT-COLLECTED.md` is not part of the template. It is a short, screened extract of TT's own dictionary, in the
same grammar, so you can see the template carrying real terms. Three of its entries (working map, handoff, dropoff) are
the same terms the bare template uses as examples, on purpose, so you can hold the example and the real entry side by
side; that is also why the checker reads it on its own (`--only optional/TT-COLLECTED.md`) and would rightly refuse the
duplicates if you loaded both. Delete it, or keep it as a worked example.

Plain Python, nothing to install. Licence: AGPL-3.0 for the code, CC BY-SA 4.0 for the text, as the rest of this repo.
