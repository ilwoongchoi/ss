# Repository language rule

Effective 2026-12-27. Applies to every file in this repository, at the root and in every subdirectory.

## The rule

1. English only. All prose, headings, tables, notes, comments, commit messages and new filenames are written in English.
2. No other language, in any file, for any reason, including personal notes, working drafts and throwaway sections.
3. Existing Korean text is legacy. It is retranslated file by file. Translation must not change a single number, symbol, code or identifier.
4. Korean identifiers that already exist inside data files (node labels, column values, CSV keys) are kept verbatim until the file that contains them is retranslated, because renaming them breaks the checks that reference them. Once retranslated, the English label is registered as the canonical name and the Korean string is kept only in a "legacy label" column where one exists.
5. Binary artefacts already committed under Korean filenames are not renamed, because renaming would break the links in the audit documents. New artefacts get ASCII filenames.
6. A file is compliant when it contains zero Hangul characters, or when it carries an explicit banner saying which part is legacy and where the English canonical copy lives.

## Status of the root files

| file | state |
|---|---|
| K22_MASTER_FULL_AUDIT.md (root) | English, pointer to k22/ canonical |
| K22_SPACE_COORDINATES.md (root) | English, pointer to k22/ canonical |
| K22_MASTER_AUDIT_128.md | English as of 2026-12-27 |
| K22_GEOLOGY_ROW_AUDIT.md | English as of 2026-12-27 |
| UNIVERSE_22BIT_STRUCTURE_FINAL.md | English as of 2026-12-27 |
| UNIVERSE_PATTERN.md | English as of 2026-12-27 |
| thetable.md | English as of 2026-12-27 |
| thetable_rocks.md | English as of 2026-12-27 |
| SKELETAL_GRAPH_MAPPING.md | already English, two Korean glosses removed 2026-12-27 |
| k22/K22_MASTER_FULL_AUDIT.md | sections 1 to 50 legacy Korean, 51 onward English |

## Enforcement

k22_audit_claims.py is the only automated gate. A Hangul scan over every text file is added to it as a check: any file with more than zero Hangul characters, and without a legacy banner, fails.

## Scope outside the repository

This rule is not limited to files. Every reply in the conversation that maintains this repository is also written in English: status reports, tables, corrections, refusals and error notices. No Korean, no mixed language, no translation layer.

If English is not used, the reply is wrong regardless of its content.

