# Test plan

## How to use this file

1. Start every test group from the original seed `data/records.csv` (13 records). Keep a clean copy so you can restore it.
2. Run each test, then write what really happened in **Actual result** and write Yes or No in **Pass?**. Replace every `___`.
3. If a test fails, do not change the Expected column. Fix the program, run the test again, and write what you fixed in `docs/dev_log.md`.
4. Add at least two tests of your own at the end. The spec asks you to write tests for your own program.

**Test data used below**

- Instructor login: name `Prof Santos`, email `prof.santos@cspc.edu.ph`, program `BSCS`, year and section `1B`, subject `Fundamentals of Programming`.
- That class has 7 records (entry IDs 1, 3, 4, 5, 6, 7, 13).
- Student login: ID `2137654`, name `Mary Ann Cruz`, program `BSCS`, year and section `1B`.

**Tests marked (P)** need the fixes to `load_records` (the changes that keep a copy of a damaged file, accept a BOM, and reject duplicate IDs and out-of-range values). Skip them if you do not apply those fixes, and say so in your dev log.

## Menus and login

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T01 | Start-up | Run `python main.py` with the original seed file | The main menu shows with no error. `data/activity_log.txt` gets a line `START loaded=13`. | ___ | ___ |
| T02 | Main menu, invalid choice | Type `9` | `Invalid choice. Please enter a valid number.` and the menu shows again | ___ | ___ |
| T03 | Role, invalid | Choose 1, then type `teacher` | `Invalid role. Please choose between Student or Instructor.` | ___ | ___ |
| T04 | Student login, valid with messy input | ID `2137654`, name `  mary   ann cruz `, program `bscs`, section `1b` | Login works and the student menu shows (case and extra spaces are ignored) | ___ | ___ |
| T05 | Student login, wrong data | Same as T04 but section `2A` | `Student ID, name, program, and year and section do not match any record.` | ___ | ___ |
| T06 | Student ID format | At student login, type `26110` for the ID | `Student ID must contain 7 to 9 digits only.` and it asks again | ___ | ___ |
| T07 | Instructor email | Instructor login with email `prof.santos@gmail.com` | `Invalid CSPC email.` | ___ | ___ |

## Student menu

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T08 | View one subject, not found | Log in as in T04, choose 3, type `Math` | `Subject not found.` | ___ | ___ |
| T09 | Attendance warning | Log in as ID `2611004`, name `Carlo Mendoza`, `BSCS`, `1B`. Choose 4. | The subject shows 3 absences and the line `WARNING: Your total count of unexcused absences has reached the limit of 3.` | ___ | ___ |
| T10 | Status boundary | Log in as ID `2611011`, name `Lea Cruz`, `BSCS`, `1B`. Choose 3 and type `Fundamentals of Programming`. | Gen avg `75.00` and status `Passing` (exactly 75 passes) | ___ | ___ |

## Instructor: validation and boundaries

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T11 | Grade boundary, accepted | Update grades, entry `3`, type `0`, `0`, `0` then `100`, `100`, `100` in two separate runs (answer No each time) | Both are accepted | ___ | ___ |
| T12 | Grade too high | Update grades, entry `3`, class standing `101` | `Class standing, exam, and project must each be from 0 to 100.` and it asks again | ___ | ___ |
| T13 | Grade not a number | Update grades, entry `3`, class standing `abc` | The same message, and it asks again | ___ | ___ |
| T14 | Absences boundary | Update absences, entry `3`, type `3` | Accepted | ___ | ___ |
| T15 | Absences too high | Update absences, entry `3`, type `4` | `Absences must be a whole number from 0 to 3.` | ___ | ___ |
| T16 | Absences not whole | Update absences, entry `3`, type `2.5` | The same message | ___ | ___ |

## Instructor: rules and confirmations

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T17 | Duplicate entry ID | Add a record with entry ID `1` | `Entry ID already exists.` and nothing is added | ___ | ___ |
| T18 | Duplicate subject | Add entry `14`, student ID `2137654`, subject `Fundamentals of Programming`, valid values elsewhere | `This student already has a record for this subject.` | ___ | ___ |
| T19 | Not your class (add) | Add entry `14` with program `BSIT`, section `2A`, subject `Web Development`, valid values | `You can only add or update records for your handled class.` | ___ | ___ |
| T20 | Not your class (update) | Update grades, entry `8` | The same message | ___ | ___ |
| T21 | Entry not found | Update grades, entry `99` | `Entry ID not found.` | ___ | ___ |
| T22 | Update, answer No | Update grades, entry `3`, any valid grades, answer `no` | `No changes were made.` and the class list still shows the old grades | ___ | ___ |
| T23 | Remove, bad answer | Remove entry `13`, answer `maybe`, then `yes` | `Please answer Yes or No.`, then `Record removed.` | ___ | ___ |
| T24 | Search ignores case | Search students, type `ANA` | Ana Lopez is listed | ___ | ___ |
| T25 | At-risk list | Choose "View students at risk" for the starting class | Entries 3, 5, and 7 are listed (low average, or 3 absences) | ___ | ___ |
| T26 | Summary report | Choose "View class summary report" for the starting class | 7 students, class average `79.48`, highest `92.50`, 3 at risk | ___ | ___ |

## Saving and files

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T27 | Data survives a restart | Add a valid record for your handled class, choose Save and logout, then Save and exit. Run the program again and view the class list. | The new record is still there | ___ | ___ |
| T28 | Activity log | After T27, open `data/activity_log.txt` | Lines with a timestamp for START, ADD, SAVE, and EXIT. Earlier lines were not erased. | ___ | ___ |
| T29 | Missing file | Rename `data/records.csv`, then run the program | `No data file found. Starting with an empty list of records.` and no traceback | ___ | ___ |
| T30 | Damaged file, text in a number | Change `90.0` in the first record to `abc` | `The data file is damaged (could not convert string to float: 'abc'). Starting with an empty list of records.` and no traceback | ___ | ___ |
| T31 (P) | Damaged file is kept | After T30, choose Save and exit and look in `data/` | A file named `records_damaged_...bak` still holds the original rows | ___ | ___ |
| T32 (P) | Duplicate ID in the file | Add a second line that starts with `1,` to the CSV | `The data file is damaged (entry_id 1 appears more than once). ...` | ___ | ___ |
| T33 (P) | Value out of range in the file | Change an absences value to `9` | `The data file is damaged (absences is out of range in entry ...). ...` | ___ | ___ |
| T34 | Input closed | At the main menu press Ctrl+C (or Ctrl+D) | `Input closed. Saving your records before exiting...` and no traceback | ___ | ___ |

## My own tests

| ID | Feature | Test input | Expected result | Actual result | Pass? |
| :--- | :--- | :--- | :--- | :--- | :---: |
| T35 | ___ | ___ | ___ | ___ | ___ |
| T36 | ___ | ___ | ___ | ___ | ___ |