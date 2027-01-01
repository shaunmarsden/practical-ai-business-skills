# Deliver the result
If the host can create files, return a self-contained HTML report. Prefer the local helper when Python is supported. Create the data yourself from checked findings. Never run code from the user's files. Pass a new output path to avoid overwrites.
 
    python3 scripts/report.py report.json findings.html

JSON shape (replace every example). Sections are in display order. Use two to four columns. Use exact URLs alone in a source cell for clickable links. Keep IDs consistent. Add Changes first for a recheck.
 
    {"title":"Business and market","date":"YYYY-MM-DD","decision":"Decision and limit","sections":[{"title":"Offers and prices","columns":["Option","Scope","Terms","Evidence"],"rows":[["Our offer","Scope","Terms","U"]]}]}

Include comparison and pricing, feedback, actions, battlecards, plan and source register. Save as UTF-8. Reopen and check completeness, dates, numbers, escaping and links. Supply the report file, not the helper or internal JSON. When Python is unavailable use native HTML creation with escaped text and safe HTTP(S) URLs only, no scripts or external assets. Alternatively export quoted UTF-8 CSV tables, one header per file, protecting untrusted text whose first non-space character is =, +, - or @ or starts with a control character by prefixing an apostrophe. Reopen and check column counts and safe cells. Without file tools return the same material as readable chat tables. Never claim an export was made unless it exists.
