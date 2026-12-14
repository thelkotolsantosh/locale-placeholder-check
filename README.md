# Locale Placeholder Check

Catch broken message templates in translated UI copy before deployment. A missing
customer name can silently disappear from a greeting, while a renamed field can
break rendering. Compare a translation against a reference without sample values.

## Setup and usage

Use Python 3.10+ and the standard library. Clone or download this repository,
open its root and supply two file paths. There are no packages or configuration
files to install.

    python check.py examples/en.json examples/es.json
    python check.py examples/en.json examples/broken.json

The first prints “3 source keys, 0 issues” and exits 0. The second exits 1
with four findings. Restore the help key and the name field, then change
{price} back to {price:.2f} to resolve both price findings. Invalid files or
arguments exit 2. Run once per language in CI and fail on any nonzero exit.

## Format and design

Use flat UTF-8 JSON objects with unique keys and string values.
For example, {"invite":"Invite {name} to {team}"} can become
{"invite":"Para {team}, invita a {name}"}. Double literal braces.

In check.py, catalog rejects duplicate keys and invalid values. fields parses
named identifiers with optional !s, !a or !r and static format specs.
compare subtracts field counts in both directions and sorts findings by key.
The examples directory contains sample catalogs. Run the tests directory with

    python -m unittest discover -s tests -v

## Boundaries

No positional fields, nested catalogs, dynamic widths or ICU syntax. Exact
spec comparisons cannot verify runtime type compatibility or translation quality.
No templates are executed or files modified. Bound input sizes because both files
load into memory. Diagnostic logs can contain keys and field names.
Batch reporting is a possible extension. See [FAQ](faq.md) and
[contribution instructions](CONTRIBUTING.md). MIT [license](LICENSE).
