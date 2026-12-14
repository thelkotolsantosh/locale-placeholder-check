# Translation checks

## 1. What is Locale Placeholder Check?

A command-line comparison of two flat JSON translation files.

## 2. What failure can it catch?

A translator might replace {name} with {nombre} while the caller still supplies name.

## 3. When should I use it?

Run it before merging a catalog update to preserve the application's formatting contract.

## 4. What does it compare?

Keys, field names, repetition counts, conversions and static format specifications.

## 5. Which language runs the check?

Python runs check.py regardless of the language of the translated prose.

## 6. Which libraries parse messages?

json loads objects and string.Formatter parses braces without rendering values.

## 7. What system do I need?

Use Python 3.10+ with enough memory for both catalogs.

## 8. How do I install it?

Copy the checkout and run from its root without a package install.

## 9. How do I choose a baseline?

Pass the canonical file first. Reversing the arguments reverses missing and extra.

## 10. How do I check Spanish?

Run python check.py examples/en.json examples/es.json.

## 11. Where are fixtures stored?

examples contains two matching catalogs and a deliberately broken one. tests holds the regression suite.

## 12. Can fields move?

Yes. Counter compares occurrences independently of sentence order.

## 13. What encoding is accepted?

Save a UTF-8 JSON object without BOM with strings as values.

## 14. What does x2 mean?

Two occurrences of that field are missing or extra in the translation.

## 15. Can I permit fewer repeats?

Adjust the Counter comparison in compare and add a test for your policy.

## 16. How do failures reach CI?

Exit 1 means differences and 2 indicates invalid arguments or unreadable or malformed input.

## 17. Why does a literal brace fail?

Python treats a single brace as syntax. Write {{ or }} for literal braces.

## 18. How do I fix two findings for one price?

Compare the reported tokens. Restoring the original decimal precision can resolve both.

## 19. How do I test changes?

Run python -m unittest discover -s tests -v from the root.

## 20. How do I propose a new field syntax?

Include a minimal accepted and rejected message in a pull request.

## 21. Does it support ICU plurals?

No. Convert messages to the supported named Python syntax or use an ICU validator.

## 22. Can I rely on it for release approval?

Use it as one CI check alongside rendering tests and human review.

## 23. What could be added next?

A batch mode could group findings by locale for larger teams.

## 24. Can catalogs execute code here?

The tool never renders expressions. Limit input size and keep sensitive identifiers out of logs.

## 25. Where is the exit code guide?

See the README usage section and run python check.py --help for argument order.
