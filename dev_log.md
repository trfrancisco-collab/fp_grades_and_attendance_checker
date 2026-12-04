# Development log

## Week 15, Entry 1 (M1: theme, problem statement, data design)

Built: I chose the Student Grade and Attendance Tracker as my theme. I wrote the problem statement, the user, the inputs and outputs, the rules, and the data design (the record fields and the CSV layout) in docs/design_document.md.

Problem: I needed a unique key for each record. A student takes several subjects, so student_id cannot be the key, and I had to decide what one record means.

Fix: I made each record one student in one subject and gave it its own entry_id. I store all records in a dictionary keyed by entry_id, so two records can never share the same key.

Learned:

- A dictionary key gives me a unique ID without extra checking code.
- gen_avg should be computed when it is shown and not stored, so it can never be out of date after a grade is updated.

Next: write the pseudocode and the flowcharts.

## Week 15, Entry 2 (M2: pseudocode, flowcharts, function table)

Built: The pseudocode for the main loop, add record, and update grades, three flowcharts, the function table, and the validation table with the regular expressions.

Problem: When I rechecked the document, the parts did not match each other.

- The flowcharts for add record and update grades still had blanks.
- The add record flowchart had a different number of input boxes than the pseudocode had inputs.
- The pseudocode repeated the same input loop for every field, but my function table planned to use helpers like ask_matching and ask_number.
- ask_number had no parameter for an error message, but each field needs its own message.

Fix: I rewrote the pseudocode to call ask_matching, ask_number, and ask_yes_no. I added an error_message parameter to the helpers and a to_upper default for program and year_section. I filled in every box in the flowcharts so each one matches a step in the pseudocode.

Learned:

- Planning the helper functions first saves me from repeating the same code in every feature.
- I should check each part of the design against the others before I start coding.

Next: check the rules again for places where the design contradicts itself.

## Week 15, Entry 3 (design fixes)

Built: I revised the design document: the case-insensitive comparisons are now in the pseudocode, I wrote where the set and the list comprehensions will be used, and I fixed the headings and the Mermaid code fences.

Problem: The document contradicted itself about year_section at student login. The inputs section listed it as typed, but the login rule said it is read from the student's records.

Fix: I decided that the student types year_section at login. A student logs in only if student_id, name, program, and year_section all match a record. I changed the inputs, the login rule, the error message, and the function table so they all agree.

Learned:

- When I change one rule, I have to search the whole document for every place it appears.
- A set is a good fit for checking whether a student already has a subject.

Next: make the seed records.csv with 10 or more fictional records, then write load_records and show_table.

## Week 15, Entry 4 (M2: file prototype)

Built: I built my records.csv data, tried how to load_records and save_records. And lastly I decided to view table that my system creates in tables.

Problem: ___ (copy the real error message or describe the wrong behavior)

```text
paste the error message here, if you had one
```

**Fix:** ___ (how you found the cause and what you changed)

**Learned:** ___

**Next:** ___

## December 4, 2026, Entry 5 (M3: all features working)

Built: After so many days of building and revising, I finally finished my program and proved that my features such as: add, view, search, update, delete, report, save works the way I want it to work. 

**Problem:** I got ___ (copy the error) when I ran ___.

```text
paste the error here
```

**Fix:** The error meant ___. The wrong line was ___ and the right line is ___.

**Learned:** ___

**Next:** ___

## December ___, 2026, Entry 6 (M4: testing and submission)

Built: I finished ___ (test_plan results, README, cleanup, zip).

Problem: ___ (a test that failed, a stray file, a wrong name, and so on)

Fix: ___

Learned: ___ (include how you used AI as a guide, and what you wrote yourself)

Next: Submit the zip to HabiCode and keep a copy.