# Design document

## 1. Problem Statement
Currently, students at Camarines Sur Polytechnic Colleges have to track their attendance on their own and wait for a long time until their grades are updated on the school portal, which makes it slow, confusing, and more of a hassle. Therefore, this project proposes to create a simple system where students can track their grades and attendance while instructors can update the grades swiftly.

### 1.1 User
The users of the system are students who use it to regularly track their grades and class attendance in each subject. The instructors can also use it to enter grades and absences efficiently.

### 1.2 Inputs

The system takes the following data:

- Menu Choice: pick from 1-2
  1. Login: role (Student or Instructor)
  2. Save and exit

Other Inputs

For students:

- student_id
- name
- program
- year_section
- Menu Choice: pick from number 1-5
  1. View my profile
  2. View all my subjects
  3. View one subject: subject
  4. View attendance summary
  5. Logout

For instructors:

- name
- cspc_email
- program_handled
- year_section_handled
- subject_handled
- Menu Choice: pick from number 1-11
  1. View my profile
  2. View class list
  3. Update grades: entry_id, new_class_standing, new_exam, new_project, confirmation
  4. Update absences: entry_id, new_absences, confirmation
  5. Add a student record: entry_id, student_id, name, program, year_section, subject, class_standing, exam, project, absences
  6. Remove a student record: entry_id, confirmation
  7. View students at risk
  8. Switch program / section / subject: new_program, new_year_section, new_subject
  9. Search students: search_text
  10. View class summary report
  11. Save and logout

### 1.3 Outputs

The system displays the following:

Main menu

- Title and menu
  1. Login: "I am a" role (Student or Instructor)
  2. Save and exit: saved message and exit message

For students:

- Welcome line: welcome message
- Student menu: options 1 to 5
  1. View my profile: name, student_id, program, and year_section
  2. View all my subjects: a table with subject, gen_avg, and absences for every subject
  3. View one subject: the class_standing, exam, project, gen_avg, absences, and status of the chosen subject
  4. View attendance summary: each subject with its number of unexcused absences, plus a warning message if the absence limit is reached
  5. Logout: logout message

For instructors:

- Welcome line: welcome message
- Instructor menu: options 1 to 11
  1. View my profile: name, cspc_email
  2. View class list: a table with row number, entry_id, student_id, name, class_standing, exam, project, gen_avg, and absences for every student in the class
  3. Update grades: the old and new class_standing, exam, and project, and the new gen_avg
  4. Update absences: the old and new number of absences
  5. Add a student record: the added record (entry_id, student_id, name, program, year_section, subject, class_standing, exam, project, gen_avg, absences)
  6. Remove a student record: the removed record
  7. View students at risk: a list of students below the passing grade or whose absences reached the limit. If there are none, it shows the "No students at risk" message.
  8. Switch program / section / subject: Now handling: new_program, new_year_section, new_subject
  9. Search students: the records whose name contains the search_text
  10. View class summary report: the number of students, the class average of gen_avg, the highest gen_avg, and the number of students at risk.
  11. Save and logout: saved message and logout message

Error messages:

- Wrong menu choice: "Invalid choice. Please enter a valid number."
- Wrong role: "Invalid role. Please choose between Student or Instructor."
- Wrong email: "Invalid CSPC email."
- Student login failed: "Student ID, name, program, and year and section do not match any record."
- Entry ID already exists: "Entry ID already exists."
- Entry ID not found: "Entry ID not found."
- Wrong entry ID: "Entry ID must contain digits only."
- Duplicate subject for a student: "This student already has a record for this subject."
- Subject not found: "Subject not found."
- Wrong student ID: "Student ID must contain 7 to 9 digits only."
- Wrong name: "Name must contain letters, spaces, hyphens, periods, and apostrophes only."
- Wrong program: "Program must contain letters only, like BSCS."
- Wrong year and section: "Year and section must be one number followed by one letter, like 1B."
- Wrong subject: "Subject must contain letters and spaces only."
- Not your class: "You can only add or update records for your handled class."
- Grade out of range: "Class standing, exam, and project must each be from 0 to 100."
- Absences invalid: "Absences must be a whole number from 0 to 3."
- Confirmation invalid: "Please answer Yes or No."
- Empty class or student list: "No records found."

### 1.4 Rules

Record rules

- Each record is one student in one subject.
- Each record is identified by entry_id, and the system rejects a record whose entry_id already exists with the message "Entry ID already exists."
- A student cannot have two records for the same subject.
- entry_id must contain digits only and must not be empty.
- student_id must contain digits only and must have between 7 and 9 digits.
- name must not be empty and must contain only letters, spaces, hyphens, periods, and apostrophes.
- program must not be empty and must contain only letters, for example "BSCS". A lowercase letter is converted to uppercase before it is checked.
- year_section must be one number followed by one letter (the year level, then the section letter), for example "1B". A lowercase letter is converted to uppercase before it is checked.
- subject must not be empty and must contain only letters and spaces.
- class_standing, exam, and project must each be a float from 0 to 100.
- absences is the total number of unexcused absences typed by the instructor, and it must be a whole number from 0 to 3.
- gen_avg is not typed or stored. The system computes it as (class_standing + exam + project) / 3.
- Every text input is cleaned first: extra spaces are removed, and uppercase and lowercase are handled the same way where the rule says so.
- When names and subjects are compared, uppercase and lowercase are ignored.

Login rules

- The role must be either "Student" or "Instructor", in any uppercase or lowercase.
- The cspc_email of an instructor must end with @my.cspc.edu.ph or @cspc.edu.ph.
- A student is logged in only if a record exists with the same student_id, the same name, the same program, and the same year_section (uppercase and lowercase ignored). The program and year_section typed at login follow the same rules as program and year_section in a record.
- program_handled, year_section_handled, and subject_handled follow the same rules as program, year_section, and subject.
- An instructor can only add, change, or update the records whose program, year_section, and subject match the ones they handle, including the class standing, exam, project, and absences. These values are compared with uppercase and lowercase ignored.
- The search ignores uppercase and lowercase.

Status rules

- The passing grade is 75 or higher.
- The absence limit is 3 unexcused absences. The limit is reached when absences are 3 or more. When it is reached, the warning message is "WARNING: Your total count of unexcused absences has reached the limit of 3."
- A student's status is "Passing" if gen_avg is 75 or higher and absences are 2 or fewer, "Failing" if gen_avg is below 75, otherwise "Warning: high absences".
- A student is "At risk" if gen_avg is below 75 or absences are 3 or more.

Change rules

- Before removing a record, the system asks for confirmation (Yes/No) and removes the record only if the answer is "Yes".
- Before updating grades or absences, the system shows the old and new values and asks for confirmation (Yes/No), and applies the change only if the answer is "Yes".
- The system refuses to update or remove a record whose entry_id does not exist and shows "Entry ID not found."

File rules

- The system loads the records from data/records.csv when it starts and saves them when the user chooses Save and exit or Save and logout.
- If the data file is missing, the system tells the user that no data file was found and starts with an empty list of records.
- If the data file is damaged, the system tells the user which problem was found and starts with an empty list of records.
- Each action (start, add, update, remove, exit) is added to data/activity_log.txt with a timestamp.
- A repeated entry_id, or a grade or absences value outside its range, in the data file also counts as damaged.
- When the data file is damaged, a copy is kept as data/records_damaged_<time>.bak so a later save cannot erase it.
- Before each save, the previous file is copied to data/records.bak, and "saved" is shown only if the save worked.
- If input is closed or the user presses Ctrl+C, the program saves before it exits.
- The log also records UPDATE ABSENCES and SAVE.

## 2. Data Design

### 2.1 Record fields

| Field | Type in Python | Meaning | Valid values |
| :--- | :--- | :--- | :--- |
| entry_id | str | Unique ID of one record (one student in one subject) | Digits only, not empty, not already used |
| student_id | str | The student's school ID number | Digits only, from 7 to 9 digits |
| name | str | The student's full name | Not empty, with letters, spaces, hyphens, periods, and apostrophes only |
| program | str | The program the student is enrolled in | Not empty and contains letters only, like BSCS |
| year_section | str | The year level and section where the student belongs | One number followed by one letter, like 1B |
| subject | str | The subject the student takes | Not empty, with letters and spaces only |
| class_standing | float | The student's overall class standing percentage in the subject | From 0 to 100 |
| exam | float | The student's overall exam percentage in the subject | From 0 to 100 |
| project | float | The student's overall project percentage in the subject | From 0 to 100 |
| absences | int | The total number of unexcused absences of the student in the subject | A whole number from 0 to 3 |

Notes

- gen_avg is not stored. It is computed as (class_standing + exam + project) / 3 whenever it is displayed, so it cannot be out of date after a grade is updated.
- Values read from the CSV file are text. When loading, the program converts class_standing, exam, and project to float() and absences to int(). A value that cannot be converted means the file is damaged.

### 2.2 Data structures

- Dictionary (all records): All records are stored in a dictionary called `records`. The key is the entry_id and the value is the record. I chose it because I can find, update, or remove a record by just simply using its entry_id, and it will not allow two records with the same entry_id.
- Dictionary (one record): One record is also a dictionary, with the field names as keys. The entry_id is the dictionary key, so it is not repeated inside each record's dictionary. `save_records` puts it back when it writes the CSV.
- List (many records): A list is used for results that contain many records, like search results and students at risk. Each item is a pair `(entry_id, record)`.
- List comprehension: Used in `class_records`, `search_records`, and `find_at_risk` to pick only the records that pass a condition (for example, the records of the handled class, or the records whose status is not "Passing").
- Tuple: A tuple is used for the CSV column names (`CSV_COLUMNS`) because they never change. Each `(entry_id, record)` pair in a result list is also a tuple.
- Set: Used in `add_record`. A set comprehension collects the lowercase subjects that the student already has, and the `in` operator checks the new subject against it. A set is the natural choice because it holds each subject only once and membership checks are simple.

### 2.3 Constants and CSV layout

Constants (written in UPPER_CASE in the code):

- BASE_DIR = the folder where main.py is stored (`Path(__file__).parent`), so the paths work in Pydroid, in VS Code, and on any other computer
- DATA_FILE = BASE_DIR / "data" / "records.csv"
- LOG_FILE = BASE_DIR / "data" / "activity_log.txt"
- PASSING_GRADE = 75
- ABSENCE_LIMIT = 3
- CSV_COLUMNS = a tuple of the column names, in the same order as the field table
- ENTRY_ID_PATTERN, STUDENT_ID_PATTERN, NAME_PATTERN, PROGRAM_PATTERN, YEAR_SECTION_PATTERN, SUBJECT_PATTERN, and EMAIL_PATTERN = the regular expressions from Section 6
- ENTRY_ID_ERROR, STUDENT_ID_ERROR, NAME_ERROR, PROGRAM_ERROR, YEAR_SECTION_ERROR, SUBJECT_ERROR, GRADE_ERROR, ABSENCE_ERROR, NOT_YOUR_CLASS, and INVALID_CHOICE = the error messages from Section 1.3, written once and reused
- MAIN_MENU, STUDENT_MENU, and INSTRUCTOR_MENU = tuples of menu labels, because the menus never change while the program runs

CSV header row:

```text
entry_id,student_id,name,program,year_section,subject,class_standing,exam,project,absences
```

Example CSV row:

```text
1,1234567,Juan Dl. Cruz,BSCS,1B,Fundamentals of Programming,90.1,90.2,90.3,1
```

## 3. Algorithm

The pseudocode calls the helper functions from the Function Table (Section 5) instead of repeating the same input loop for every field.

### 3.1 Main loop

```text
START

  # PART A: set up
  SET running to True

  # PART B: load the data file
  OUTPUT "Loading records..."
  SET records to the result of load_records()
  CALL log_event("START", loaded=number of records)

  # PART C: the main menu loop
  DO
    OUTPUT the title and the menu (1. Login, 2. Save and exit)
    INPUT menu_choice
    SET menu_choice to menu_choice with extra spaces removed

    IF menu_choice is 1
      INPUT role
      SET role to role with extra spaces removed and in lowercase

      IF role is "student"
        SET student_records to the result of student_login(records)
        IF student_records is not empty
          OUTPUT "Welcome, " followed by the student's name
          CALL student_menu(student_records)
        ELSE
          OUTPUT "Student ID, name, program, and year and section do not match any record."

      ELSE IF role is "instructor"
        SET instructor to the result of instructor_login()
        IF instructor is not None
          OUTPUT "Welcome, " followed by the instructor's name
          CALL instructor_menu(records, instructor)
        ELSE
          OUTPUT "Invalid CSPC email."

      ELSE
        OUTPUT "Invalid role. Please choose between Student or Instructor."

    ELSE IF menu_choice is 2
      IF save_records(records) succeeds
        CALL log_event("EXIT", saved=number of records)
        OUTPUT "Records saved. Thank you for using the system."
        SET running to False

    ELSE
      OUTPUT "Invalid choice. Please enter a valid number."
  WHILE running is True

END
```

### 3.2 Helper: load_records

```text
START load_records(path=DATA_FILE)

  SET records to an empty dictionary

  TRY
    OPEN path and read it with csv.DictReader
    IF the header row does not match CSV_COLUMNS, treat the file as damaged
    FOR EACH row in the file
      IF the row has more values than columns, treat the file as damaged
      IF entry_id is already in records, treat the file as damaged
      CONVERT class_standing, exam, and project to float and absences to int
      IF a grade is outside 0 to 100, or absences is outside 0 to 3, treat the file as damaged
      SET records[entry_id] to the rest of the row
  EXCEPT FileNotFoundError
    OUTPUT "No data file found. Starting with an empty list of records."
  EXCEPT KeyError, ValueError, or TypeError
    OUTPUT "The data file is damaged (problem found). Starting with an empty list of records."
    CALL backup_damaged_file(path)
    SET records to an empty dictionary

  RETURN records

END load_records
```

### 3.3 Feature 1: Add a record

```text
START add_record(records, instructor)

  # PART A: entry_id
  SET entry_id to ask_matching("Entry ID: ", ENTRY_ID_PATTERN,
                               "Entry ID must contain digits only.")
  IF entry_id is already a key in records
    OUTPUT "Entry ID already exists."
    END add_record

  # PART B: the text fields (each one asks until valid)
  SET student_id to ask_matching("Student ID: ", STUDENT_ID_PATTERN,
                                 "Student ID must contain 7 to 9 digits only.")
  SET name to ask_matching("Name: ", NAME_PATTERN,
                           "Name must contain letters, spaces, hyphens, periods, and apostrophes only.")
  SET program to ask_matching("Program: ", PROGRAM_PATTERN,
                              "Program must contain letters only, like BSCS.", to_upper=True)
  SET year_section to ask_matching("Year and section: ", YEAR_SECTION_PATTERN,
                                   "Year and section must be one number followed by one letter, like 1B.",
                                   to_upper=True)
  SET subject to ask_matching("Subject: ", SUBJECT_PATTERN,
                              "Subject must contain letters and spaces only.")

  # PART C: the numeric fields (each one asks until valid)
  SET class_standing to ask_number("Class standing: ",
                                   "Class standing, exam, and project must each be from 0 to 100.")
  SET exam to ask_number("Exam: ",
                         "Class standing, exam, and project must each be from 0 to 100.")
  SET project to ask_number("Project: ",
                            "Class standing, exam, and project must each be from 0 to 100.")
  SET absences to ask_number("Absences: ",
                             "Absences must be a whole number from 0 to 3.",
                             kind=int, minimum=0, maximum=ABSENCE_LIMIT)

  # PART D: other rule checks (uppercase and lowercase are ignored)
  SET subjects_taken to a set of the lowercase subject of every record in records
      that has the same student_id
  IF the lowercase subject is in subjects_taken
    OUTPUT "This student already has a record for this subject."
    END add_record
  IF program is not program_handled
     OR year_section is not year_section_handled
     OR the lowercase subject is not the lowercase subject_handled
    OUTPUT "You can only add or update records for your handled class."
    END add_record

  # PART E: build and store
  SET new_record to a dictionary with student_id, name, program, year_section,
      subject, class_standing, exam, project, and absences
  SET records[entry_id] to new_record

  # PART F: log and report
  CALL log_event("ADD", entry_id=entry_id)
  OUTPUT "Student record added successfully."
  OUTPUT the added record and its gen_avg from compute_gen_avg()
  OUTPUT the program, year_section, and subject of the added record

END add_record
```

### 3.4 Feature 2: Update grades (Instructor)

```text
START update_grades(records, instructor)

  # PART A: find the record
  SET entry_id to ask_matching("Entry ID: ", ENTRY_ID_PATTERN,
                               "Entry ID must contain digits only.")
  IF entry_id is not a key in records
    OUTPUT "Entry ID not found."
    END update_grades

  # PART B: check the instructor's class (uppercase and lowercase are ignored)
  SET record to records[entry_id]
  IF the record's program is not program_handled
     OR the record's year_section is not year_section_handled
     OR the lowercase record's subject is not the lowercase subject_handled
    OUTPUT "You can only add or update records for your handled class."
    END update_grades

  # PART C: show current values, then ask for new ones
  SET old_class_standing to record["class_standing"]
  SET old_exam to record["exam"]
  SET old_project to record["project"]
  SET old_gen_avg to compute_gen_avg(old_class_standing, old_exam, old_project)

  OUTPUT the current class_standing, exam, project, and gen_avg

  SET new_class_standing to ask_number("New class standing: ",
                                       "Class standing, exam, and project must each be from 0 to 100.")
  SET new_exam to ask_number("New exam: ",
                             "Class standing, exam, and project must each be from 0 to 100.")
  SET new_project to ask_number("New project: ",
                                "Class standing, exam, and project must each be from 0 to 100.")
  SET new_gen_avg to compute_gen_avg(new_class_standing, new_exam, new_project)

  # PART D: confirm
  OUTPUT the old and new class_standing, exam, project, and gen_avg
  SET confirmed to ask_yes_no("Apply these changes? (Yes/No): ")

  IF confirmed is True
    SET record["class_standing"] to new_class_standing
    SET record["exam"] to new_exam
    SET record["project"] to new_project
    CALL log_event("UPDATE GRADES", entry_id=entry_id, gen_avg=new_gen_avg)
    OUTPUT "Grades updated successfully."
    OUTPUT the old and new class_standing, exam, project, and gen_avg
  ELSE
    OUTPUT "No changes were made."

END update_grades
```

## 4. Flowchart

### 4.1 Main program flow

```mermaid
flowchart TD
    A([Start]) --> B["Set records to<br/>an empty dictionary"]
    B --> C["Load records from<br/>data/records.csv"]
    C --> D{"File status?"}
    D -->|Missing| E["Show no data<br/>file message"]
    D -->|Damaged| F["Show damaged file message<br/>and start empty"]
    D -->|OK| G["Write START to log"]
    E --> G
    F --> G
    G --> H["Show main menu"]
    H --> I[/"Input menu choice"/]
    I --> J{"Menu choice?"}
    J -->|1 Login| K[/"Input role"/]
    J -->|2 Save and exit| S["Save records"]
    J -->|Other| T["Show invalid<br/>choice message"]
    T --> H
    K --> L{"Role?"}
    L -->|Student| M["Student login"]
    L -->|Instructor| N["Instructor login"]
    L -->|Other| O["Show invalid<br/>role message"]
    O --> H
    M --> P{"Login correct?"}
    P -->|Yes| PW["Show welcome<br/>message"]
    PW --> Q["Student menu"]
    P -->|No| R["Show login<br/>failed message"]
    Q --> H
    R --> H
    N --> U{"Login correct?"}
    U -->|Yes| UW["Show welcome<br/>message"]
    UW --> V["Instructor menu"]
    U -->|No| W["Show invalid<br/>CSPC email message"]
    V --> H
    W --> H
    S --> S2{"Saved?"}
    S2 -->|No| H
    S2 -->|Yes| X["Write EXIT to log"]
    X --> Y["Show saved and<br/>thank you message"]
    Y --> Z([End])
```

### 4.2 Add a record

```mermaid
flowchart TD
    A([Start add_record]) --> B[/"Input entry_id<br/>until valid"/]
    B --> C{"entry_id already<br/>in records?"}
    C -->|Yes| D["Show 'Entry ID<br/>already exists.'"]
    D --> Z([End add_record])
    C -->|No| E[/"Input student_id<br/>until valid"/]
    E --> F[/"Input name<br/>until valid"/]
    F --> G[/"Input program<br/>until valid"/]
    G --> H[/"Input year_section<br/>until valid"/]
    H --> I[/"Input subject<br/>until valid"/]
    I --> J[/"Input class_standing,<br/>exam, and project<br/>until valid"/]
    J --> K[/"Input absences<br/>until valid"/]
    K --> L{"Student already has<br/>this subject?"}
    L -->|Yes| M["Show 'This student already has<br/>a record for this subject.'"]
    M --> Z
    L -->|No| N{"Not the instructor's<br/>handled class?"}
    N -->|Yes| O["Show 'You can only add or update<br/>records for your handled class.'"]
    O --> Z
    N -->|No| P["Build new_record<br/>and store it in records"]
    P --> Q["Write ADD entry_id to log"]
    Q --> R["Show 'Student record<br/>added successfully.'"]
    R --> S["Show the added record<br/>and its gen_avg"]
    S --> Z
```

### 4.3 Update grades

```mermaid
flowchart TD
    A([Start update_grades]) --> B[/"Input entry_id<br/>until valid"/]
    B --> C{"entry_id not<br/>in records?"}
    C -->|Yes| D["Show 'Entry ID<br/>not found.'"]
    D --> Z([End update_grades])
    C -->|No| E{"Not the instructor's<br/>handled class?"}
    E -->|Yes| F["Show 'You can only add or update<br/>records for your handled class.'"]
    F --> Z
    E -->|No| G["Save the old class_standing,<br/>exam, and project"]
    G --> H["Show the current values<br/>and gen_avg"]
    H --> I[/"Input new_class_standing,<br/>new_exam, and new_project<br/>until valid"/]
    I --> J["Compute new_gen_avg"]
    J --> K["Show the old and new values"]
    K --> L[/"Input confirmation<br/>until Yes or No"/]
    L --> M{"Answer is Yes?"}
    M -->|Yes| N["Update the three values<br/>in records"]
    N --> O["Write UPDATE GRADES<br/>entry_id to log"]
    O --> P["Show 'Grades updated<br/>successfully.'"]
    P --> Q["Show the old and new values<br/>and gen_avg"]
    Q --> Z
    M -->|No| R["Show 'No changes<br/>were made.'"]
    R --> Z
```

## 5. Function Table

| Function | Parameters | Returns | Purpose |
| :--- | :--- | :--- | :--- |
| load_records | path=DATA_FILE | dictionary of records (empty if the file is missing or damaged) | Read the CSV into the records dictionary, handling a missing or damaged file |
| save_records | records, path=DATA_FILE | True if the file was saved, False if not | Write all records to the CSV, header row first, and keep the previous file as records.bak |
| log_event | action, **details | nothing | Append one timestamped line to the activity log |
| ask_matching | prompt, pattern, error_message, to_upper=False | the cleaned valid text | Clean the input (extra spaces removed, uppercase if to_upper is True) and ask again until it fully matches the regex pattern, showing error_message when it does not |
| ask_number | prompt, error_message, kind=float, minimum=0, maximum=100 | the valid number | Ask until a number of the given kind is within the range, showing error_message when it is not |
| ask_yes_no | prompt | True for yes, False for no | Ask for confirmation until the answer is Yes or No |
| compute_gen_avg | class_standing, exam, project | the average as a float | Compute the average of the three percentages |
| get_status | gen_avg, absences | "Passing", "Failing", or "Warning: high absences" | Decide a record's status |
| show_table | rows | nothing | Print records as an aligned table with row numbers (uses enumerate) |
| student_login | records | list of the student's records (empty if no match) | Ask student_id, name, program, and year_section (validated like a record's fields), and find the matching records |
| instructor_login | none | dictionary with the name, email, and handled class (None if the email is invalid) | Ask the instructor's details and check the email domain |
| student_menu | student_records | nothing | Menu loop for students until Logout |
| view_student_profile | student_records | nothing | Show name, student_id, program, and year_section |
| view_all_subjects | student_records | nothing | Show each subject with gen_avg and absences |
| view_one_subject | record | nothing | Show one subject (one record) in detail with its status |
| view_attendance_summary | student_records | nothing | Show absences per subject, with a warning when the limit is reached |
| instructor_menu | records, instructor | nothing | Menu loop for instructors until Save and logout |
| view_instructor_profile | instructor | nothing | Show the instructor's name and email |
| class_records | records, instructor | list of (entry_id, record) pairs in the handled class | Use a list comprehension to collect the records of the handled class |
| switch_class | instructor | nothing | Change the handled program, year and section, and subject |
| add_record | records, instructor | nothing | Add a validated record; uses a set of the student's subjects to reject a duplicate subject |
| update_grades | records, instructor | nothing | Change the three grades after confirmation |
| update_absences | records, instructor | nothing | Change absences after confirmation |
| remove_record | records, instructor | nothing | Delete a record after confirmation |
| search_records | records, instructor, search_text | list of (entry_id, record) pairs | Use a list comprehension to find records in the class whose name contains the text, ignoring case |
| find_at_risk | records, instructor | list of (entry_id, record) pairs | Use a list comprehension to return the class records whose status is not "Passing" |
| show_report | records, instructor | nothing | Show the summary statistics |
| main | none | nothing | Load the data, run the main menu loop, and save on exit |
| backup_damaged_file | path | nothing | Copy a damaged data file to a timestamped .bak |
| record_gen_avg | record | the average as a float | Compute gen_avg for one record dictionary |
| is_handled_class | record, instructor | True or False | Check a record against the handled class, ignoring case |
| print_menu | title, options | nothing | Print a numbered menu (uses enumerate) |
| show_grade_change | old_grades, new_grades | nothing | Show old and new grades and gen_avg side by side (uses zip) |
| find_own_record | records, instructor | (entry_id, record) or None | Ask an entry ID and return the record only if it exists and is in the handled class |


## 6. Validation Rules

All patterns are checked with `re.fullmatch()` after the input is cleaned (extra spaces removed, and uppercase or lowercase applied where the rule says so).

| Field | Regular expression | Valid example | Invalid example |
| :--- | :--- | :--- | :--- |
| entry_id | `[0-9]+` | `1` | `1a` |
| student_id | `[0-9]{7,9}` | `2611001` | `26110` |
| name | `[A-Za-z][A-Za-z .'-]*` | `Ana D. Santos` | `Ana123` |
| program | `[A-Z]+` | `BSCS` | `3SCS` |
| year_section | `[0-9][A-Z]` | `1B` | `10Z` |
| subject | `[A-Za-z][A-Za-z ]*` | `Fundamentals of Programming` | `101Fundamentals` |
| cspc_email | `[A-Za-z0-9._%+-]+@(my\.)?cspc\.edu\.ph` | `juan.delacruz@my.cspc.edu.ph` | `juan.delacruz@gmail.com` |

Fields checked by conversion and range, not by regex:

| Field | Check | Valid | Invalid |
| :--- | :--- | :--- | :--- |
| class_standing, exam, project | `float()` and from 0 to 100 | `98.4` | `101.2` |
| absences | `int()` and from 0 to 3 | `2` | `5` |

`program_handled`, `year_section_handled`, and `subject_handled` use the same patterns as `program`, `year_section`, and `subject`.