# Issue and error tracking template
Version 0.1 candidate, prepared 5 October 2026 for TT First Post.

An empty reusable tracking system, a local checker/report builder, report forms,
and optional fictional examples. Issues, observed errors, fix trials and record
changes are separate. Nothing imports private records or publishes a site.

## Try the Matrix

Use Python 3.12 or later. The checker uses the standard library. In the template directory run

~~~text
python track.py matrix optional/example.jsonl
~~~

The fictional ledger has one open workflow issue, one error observation and one
passing synthetic trial. The issue stays open. The trial tested a fixture.
Compare the counts with the three lines in the file.

The Matrix reads one validated ledger and prints local JSON. Even small counts
can identify a case. Keep this output private. Use the screened report route for
publication. See [SCHEMA.md](SCHEMA.md) for what the totals mean.

## Start your own ledger

The included `ledger.jsonl` is already empty. Check it with `python track.py check ledger.jsonl`.
For real work, copy the template outside any public checkout and use a fresh filename.

~~~text
python track.py init my-ledger.jsonl
python track.py check my-ledger.jsonl
python track.py score my-ledger.jsonl
python track.py digest my-ledger.jsonl
python track.py report my-ledger.jsonl
python -m unittest -v test_track.py
~~~
Initialization creates one empty ledger file; its parent must already exist.
It refuses an existing destination. Prepare records explicitly,
retain a previous baseline, and validate before rendering:
~~~text
python track.py check my-ledger.jsonl --baseline previous.jsonl
python track.py report my-ledger.jsonl --public --output approved-report.md
~~~
Public report generation writes a local file. It requires current recorded
screening, which is evidence of review, not authenticated human authority.

## Files
SCHEMA.md gives exact fields and CLI; SCHEMA.json holds the same schema in
machine form. ISSUE-RECORD.md and ERROR-RECORD.md are complete English forms;
RAPPORTSKJEMA-NO.md supplies Norwegian forms. GITHUB-ISSUE-REPORT.md and
GITHUB-ERROR-REPORT.md are the same two forms as GitHub issue templates.
ISSUE-POLICY.md and FEIL-OG-SAKSPOLITIKK-NO.md are the reporting policy in
English and Norwegian.
SCORING.md, WORKFLOW.md and PUBLICATION-SCREENING.md explain the lifecycle.
FIRST-POST-EN.md and FIRST-POST-NO.md are prepared explanatory copy.
optional/ holds only fictional examples. tests/ holds the results of the
template's own test run and two sample reports. PACKAGE-MANIFEST.json lists
every other file with its size and SHA-256, so a copy can be compared with
this release.
optional/ holds fictional examples. tests/ preserves earlier results and
sample reports. Run the suite above to check the current code.

The ledger you select is the source for derived reports. Use one writer and retained baselines. This version supplies validation
and reporting; editing records is explicit. It installs no global error hook,
automatic observer or deployment service.

This template is the reusable system on its own. A project that already keeps
an issue register maps its fields onto this ledger explicitly, or leaves them
unknown; nothing here replaces an existing record.

Full open reports retain origin and evidence. Lighter fixed-public reports
omit quotes and absolute origin pointers, retaining fix trials, validation
scope, uncertainty and reopening conditions.

Checks establish declared structure and consistency in selected files. They
do not prove complete history, true cause, total incident counts, human
authority, semantic reading, live operation or publication.

License: SPDX AGPL-3.0-only, matching the planned TT template release.
Carry the site's existing LICENSE into the adopted release folder.

