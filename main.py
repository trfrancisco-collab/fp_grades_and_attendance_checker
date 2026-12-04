# Final Project: Grades and Attendance Tracker
"""Grades and attendance tracker for CSPC (console application).

Layout of this file: imports, constants, file functions, input helpers,
small helpers, display functions, feature functions,
menus, main().
"""

import csv
import re
from datetime import datetime
from pathlib import Path

# ----------------------------------------------------------------------
# Constants (UPPER_CASE). Paths are built from this file's folder so they
# work in Pydroid and in VS Code, and on any other computer.
# ----------------------------------------------------------------------
BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "records.csv"
LOG_FILE = BASE_DIR / "data" / "activity_log.txt"

PASSING_GRADE = 75
ABSENCE_LIMIT = 3

CSV_COLUMNS = (
    "entry_id", "student_id", "name", "program", "year_section",
    "subject", "class_standing", "exam", "project", "absences",
)

# Regular expressions (checked with fullmatch, see design document Section 6).
ENTRY_ID_PATTERN = re.compile(r"[0-9]+")
STUDENT_ID_PATTERN = re.compile(r"[0-9]{7,9}")
NAME_PATTERN = re.compile(r"[A-Za-z][A-Za-z .'-]*")
PROGRAM_PATTERN = re.compile(r"[A-Z]+")
YEAR_SECTION_PATTERN = re.compile(r"[0-9][A-Z]")
SUBJECT_PATTERN = re.compile(r"[A-Za-z][A-Za-z ]*")
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@(my\.)?cspc\.edu\.ph")

# Error messages (same wording as design document Section 1.3). Keeping
# them in constants means each message is written once and reused.
ENTRY_ID_ERROR = "Entry ID must contain digits only."
STUDENT_ID_ERROR = "Student ID must contain 7 to 9 digits only."
NAME_ERROR = "Name must contain letters, spaces, hyphens, periods, and apostrophes only."
PROGRAM_ERROR = "Program must contain letters only, like BSCS."
YEAR_SECTION_ERROR = "Year and section must be one number followed by one letter, like 1B."
SUBJECT_ERROR = "Subject must contain letters and spaces only."
GRADE_ERROR = "Class standing, exam, and project must each be from 0 to 100."
ABSENCE_ERROR = "Absences must be a whole number from 0 to 3."
NOT_YOUR_CLASS = "You can only add or update records for your handled class."
INVALID_CHOICE = "Invalid choice. Please enter a valid number."

# Menus are tuples of labels: they never change while the program runs.
MAIN_MENU = ("Login", "Save and exit")
STUDENT_MENU = (
    "View my profile", "View all my subjects", "View one subject",
    "View attendance summary", "Logout",
)
INSTRUCTOR_MENU = (
    "View my profile", "View class list", "Update grades",
    "Update absences", "Add a student record", "Remove a student record",
    "View students at risk", "Switch program / section / subject",
    "Search students", "View class summary report", "Save and logout",
)


# ======================================================================
# FILE FUNCTIONS
# ======================================================================
def backup_damaged_file(path):
    """Copy a damaged data file to a timestamped .bak so a later save cannot erase it."""
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = Path(path).with_name(f"records_damaged_{stamp}.bak")
    try:
        backup.write_bytes(Path(path).read_bytes())
        print(f"A copy of the damaged file was kept as {backup.name}.")
    except OSError:
        print("The damaged file could not be copied.")


def load_records(path=DATA_FILE):
    """Read the CSV into a dictionary: entry_id -> record.

    The three grades become floats and absences becomes an int.
    Returns an empty dictionary if the file is missing or damaged.
    """
    records = {}
    try:
        # utf-8-sig also accepts files saved with a BOM (Windows Notepad does this).
        with open(path, newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            if tuple(reader.fieldnames or ()) != CSV_COLUMNS:
                raise ValueError("the header row does not match the expected columns")
            for row in reader:
                if None in row:
                    raise ValueError("a row has more values than columns")
                record = dict(row)
                entry_id = record.pop("entry_id")
                if entry_id in records:
                    raise ValueError(f"entry_id {entry_id} appears more than once")
                record["class_standing"] = float(record["class_standing"])
                record["exam"] = float(record["exam"])
                record["project"] = float(record["project"])
                record["absences"] = int(record["absences"])
                for key in ("class_standing", "exam", "project"):
                    if not 0 <= record[key] <= 100:
                        raise ValueError(f"{key} is out of range in entry {entry_id}")
                if not 0 <= record["absences"] <= ABSENCE_LIMIT:
                    raise ValueError(f"absences is out of range in entry {entry_id}")
                records[entry_id] = record
    except FileNotFoundError:
        print("No data file found. Starting with an empty list of records.")
        return {}
    except (KeyError, ValueError, TypeError) as error:
        print(f"The data file is damaged ({error}). Starting with an empty list of records.")
        backup_damaged_file(path)
        return {}
    return records


def save_records(records, path=DATA_FILE):
    """Write all records to the CSV file, header row first.

    Returns True if the file was saved and False if something went wrong,
    so the caller never says "saved" when it was not.
    """
    path = Path(path)
    try:
        # Create the data folder if it is missing, otherwise open() would fail.
        path.parent.mkdir(exist_ok=True)
        # Keep the previous version as records.bak. Why: if the old file was
        # damaged, or this write fails halfway, the user still has a copy.
        if path.exists():
            path.with_suffix(".bak").write_bytes(path.read_bytes())
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_COLUMNS)
            writer.writeheader()
            for entry_id, record in records.items():
                # load_records removed entry_id from the record (it is the
                # dictionary key), so it is put back for the CSV row.
                row = dict(record)
                row["entry_id"] = entry_id
                writer.writerow(row)
    except OSError as error:
        print(f"  Could not save the data file ({error}).")
        return False
    return True


def log_event(action, **details):
    """Append one timestamped line to the activity log.

    **details collects any extra name=value pairs, so each action can log
    different information, e.g. log_event("ADD", entry_id="5").
    """
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    extras = " ".join(f"{key}={value}" for key, value in details.items())
    line = f"{stamp} | {action} {extras}".rstrip()
    try:
        LOG_FILE.parent.mkdir(exist_ok=True)
        # "a" (append) adds to the end and never erases earlier lines.
        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(line + "\n")
    except OSError as error:
        print(f"  Warning: could not write to the activity log ({error}).")


# ======================================================================
# INPUT HELPERS (written once, reused by every feature)
# ======================================================================
def ask_matching(prompt, pattern, error_message, to_upper=False):
    """Ask until the cleaned input fully matches the regex pattern."""
    while True:
        # split() then join() removes extra spaces at the ends AND in the middle.
        text = " ".join(input(prompt).split())
        if to_upper:
            text = text.upper()
        # fullmatch (not match/search) so extra characters can never slip in.
        if pattern.fullmatch(text):
            return text
        print(f"  {error_message}")


def ask_number(prompt, error_message, kind=float, minimum=0, maximum=100):
    """Ask until a number of the given kind is between minimum and maximum."""
    while True:
        try:
            value = kind(input(prompt).strip())
        except ValueError:
            print(f"  {error_message}")
            continue
        # Written as minimum <= value <= maximum on purpose: the text "nan"
        # converts to a float but fails every comparison, so it is rejected.
        if minimum <= value <= maximum:
            return value
        print(f"  {error_message}")


def ask_yes_no(prompt):
    """Ask until the answer is Yes or No. Return True for Yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("yes", "no"):
            return answer == "yes"
        print("  Please answer Yes or No.")


# ======================================================================
# SMALL HELPERS (calculations and checks used in many places)
# ======================================================================
def compute_gen_avg(class_standing, exam, project):
    """Return the average of the three percentages as a float."""
    return (class_standing + exam + project) / 3


def record_gen_avg(record):
    """Return the gen_avg of one record dictionary."""
    return compute_gen_avg(record["class_standing"], record["exam"], record["project"])


def get_status(gen_avg, absences):
    """Return "Passing", "Failing", or "Warning: high absences"."""
    # Failing is checked first so a failing student with 3 absences is "Failing".
    if gen_avg < PASSING_GRADE:
        return "Failing"
    elif absences >= ABSENCE_LIMIT:
        return "Warning: high absences"
    else:
        return "Passing"


def is_handled_class(record, instructor):
    """Return True if the record belongs to the instructor's handled class."""
    # One place for this rule, so add, update, remove, and the class list
    # all agree. Upper/lowercase is ignored, as in the design rules.
    return (record["program"].upper() == instructor["program"]
            and record["year_section"].upper() == instructor["year_section"]
            and record["subject"].lower() == instructor["subject"].lower())


def print_menu(title, options):
    """Print a numbered menu from a tuple of labels."""
    print(f"\n=== {title} ===")
    for number, label in enumerate(options, start=1):
        print(f"  {number}. {label}")


# ======================================================================
# DISPLAY FUNCTIONS
# ======================================================================
def show_table(rows):
    """Print (entry_id, record) pairs as an aligned table with row numbers."""
    if not rows:
        print("No records found.")
        return

    print(f"{'No.':<5}{'Entry':<7}{'Student ID':<12}{'Name':<24}"
          f"{'Class':>8}{'Exam':>8}{'Project':>9}{'Gen Avg':>9}{'Abs':>5}")
    print("-" * 87)
    for number, (entry_id, record) in enumerate(rows, start=1):
        gen_avg = compute_gen_avg(record["class_standing"], record["exam"], record["project"])
        print(f"{number:<5}{entry_id:<7}{record['student_id']:<12}{record['name']:<24}"
              f"{record['class_standing']:>8.1f}{record['exam']:>8.1f}{record['project']:>9.1f}"
              f"{gen_avg:>9.2f}{record['absences']:>5}")


def view_instructor_profile(instructor):
    """Show the instructor's name and CSPC email."""
    print(f"Name  : {instructor['name']}")
    print(f"Email : {instructor['email']}")


def view_student_profile(student_records):
    """Show the student's name, student_id, program, and year_section."""
    record = student_records[0][1]
    print(f"Name          : {record['name']}")
    print(f"Student ID    : {record['student_id']}")
    print(f"Program       : {record['program']}")
    print(f"Year/Section  : {record['year_section']}")


def view_all_subjects(student_records):
    """Show a table with subject, gen_avg, and absences for every subject."""
    print(f"{'Subject':<30}{'Gen Avg':>9}{'Absences':>10}")
    print("-" * 49)
    for _, record in student_records:
        print(f"{record['subject']:<30}{record_gen_avg(record):>9.2f}{record['absences']:>10}")


def view_one_subject(record):
    """Show one subject in detail, including the status."""
    gen_avg = record_gen_avg(record)
    status = get_status(gen_avg, record["absences"])
    print(f"Subject        : {record['subject']}")
    print(f"Class standing : {record['class_standing']:.1f}")
    print(f"Exam           : {record['exam']:.1f}")
    print(f"Project        : {record['project']:.1f}")
    print(f"Gen avg        : {gen_avg:.2f}")
    print(f"Absences       : {record['absences']}")
    print(f"Status         : {status}")


def view_attendance_summary(student_records):
    """Show absences per subject, with a warning if the limit is reached."""
    for _, record in student_records:
      print(f"{record['subject']:<30}{record['absences']:>3} unexcused absence(s)")
    if record["absences"] >= ABSENCE_LIMIT:
        print(f"  WARNING: Your total count of unexcused absences has reached the limit of {ABSENCE_LIMIT}.")


def show_grade_change(old_grades, new_grades):
    """Show the old and new class_standing, exam, project, and gen_avg."""
    print(f"{'Item':<16}{'Old':>8}{'New':>8}")
    labels = ("Class standing", "Exam", "Project")
    for label, old, new in zip(labels, old_grades, new_grades):
        print(f"{label:<16}{old:>8.1f}{new:>8.1f}")
        print(f"{'Gen avg':<16}{compute_gen_avg(*old_grades):>8.2f}{compute_gen_avg(*new_grades):>8.2f}")


def show_report(records, instructor):
    """Show the summary statistics for the instructor's class."""
    rows = class_records(records, instructor)
    if not rows:
        print("No records found.")
        return
        gen_avgs = [record_gen_avg(record) for _, record in rows]
        print("\nCLASS SUMMARY REPORT")
        print(f"Number of students : {len(rows)}")
        print(f"Class average      : {sum(gen_avgs) / len(gen_avgs):.2f}")
        print(f"Highest gen avg    : {max(gen_avgs):.2f}")
        print(f"Students at risk   : {len(find_at_risk(records, instructor))}")


# ======================================================================
# FEATURE FUNCTIONS
# ======================================================================
def student_login(records):
    """Ask for the student's details and return their records.

    Returns a list of (entry_id, record) pairs, empty if nothing matches.
    """
    student_id = ask_matching("Student ID: ", STUDENT_ID_PATTERN, STUDENT_ID_ERROR)
    name = ask_matching("Name: ", NAME_PATTERN, NAME_ERROR)
    program = ask_matching("Program: ", PROGRAM_PATTERN, PROGRAM_ERROR, to_upper=True)
    year_section = ask_matching("Year and section: ", YEAR_SECTION_PATTERN,
                                YEAR_SECTION_ERROR, to_upper=True)
    # Names are compared in lowercase so "ana lopez" matches "Ana Lopez".
    return [(entry_id, record) for entry_id, record in records.items()
            if record["student_id"] == student_id
            and record["name"].lower() == name.lower()
            and record["program"].upper() == program
            and record["year_section"].upper() == year_section]


def instructor_login():
    """Ask for the instructor's details and return them as a dictionary.

    Returns None if the CSPC email is not valid.
    """
    name = ask_matching("Name: ", NAME_PATTERN, NAME_ERROR)
    email = input("CSPC email: ").strip().lower()
    if not EMAIL_PATTERN.fullmatch(email):
        return None
    program = ask_matching("Program handled: ", PROGRAM_PATTERN, PROGRAM_ERROR,
                           to_upper=True)
    year_section = ask_matching("Year and section handled: ", YEAR_SECTION_PATTERN,
                                YEAR_SECTION_ERROR, to_upper=True)
    subject = ask_matching("Subject handled: ", SUBJECT_PATTERN, SUBJECT_ERROR)
    return {"name": name, "email": email, "program": program,
            "year_section": year_section, "subject": subject}


def class_records(records, instructor):
    """Return the (entry_id, record) pairs of the instructor's handled class."""
    return [(entry_id, record) for entry_id, record in records.items()
            if is_handled_class(record, instructor)]


def switch_class(instructor):
    """Change the program, year and section, and subject being handled."""
    # The instructor dictionary is changed in place, so the menu that called
    # this function sees the new class right away.
    instructor["program"] = ask_matching("New program: ", PROGRAM_PATTERN,
                                         PROGRAM_ERROR, to_upper=True)
    instructor["year_section"] = ask_matching("New year and section: ",
                                              YEAR_SECTION_PATTERN,
                                              YEAR_SECTION_ERROR, to_upper=True)
    instructor["subject"] = ask_matching("New subject: ", SUBJECT_PATTERN, SUBJECT_ERROR)
    print(f"Now handling: {instructor['program']} {instructor['year_section']} "
          f"- {instructor['subject']}")


def find_own_record(records, instructor):
    """Ask for an entry ID and return (entry_id, record) if it can be changed.

    Prints the reason and returns None if the entry ID does not exist or the
    record is not in the instructor's handled class.
    """
    entry_id = ask_matching("Entry ID: ", ENTRY_ID_PATTERN, ENTRY_ID_ERROR)
    if entry_id not in records:
        print("  Entry ID not found.")
        return None
    record = records[entry_id]
    if not is_handled_class(record, instructor):
        print(f"  {NOT_YOUR_CLASS}")
        return None
    return entry_id, record


def add_record(records, instructor):
    """Ask for each field, validate it, and store a new record."""
    entry_id = ask_matching("Entry ID: ", ENTRY_ID_PATTERN, ENTRY_ID_ERROR)
    if entry_id in records:
        print("  Entry ID already exists.")
        return

    student_id = ask_matching("Student ID: ", STUDENT_ID_PATTERN, STUDENT_ID_ERROR)
    name = ask_matching("Name: ", NAME_PATTERN, NAME_ERROR)
    program = ask_matching("Program: ", PROGRAM_PATTERN, PROGRAM_ERROR, to_upper=True)
    year_section = ask_matching("Year and section: ", YEAR_SECTION_PATTERN,
                                YEAR_SECTION_ERROR, to_upper=True)
    subject = ask_matching("Subject: ", SUBJECT_PATTERN, SUBJECT_ERROR)
    class_standing = ask_number("Class standing: ", GRADE_ERROR)
    exam = ask_number("Exam: ", GRADE_ERROR)
    project = ask_number("Project: ", GRADE_ERROR)
    absences = ask_number("Absences: ", ABSENCE_ERROR,
                          kind=int, minimum=0, maximum=ABSENCE_LIMIT)

    # A set of lowercase subjects this student already has. Sets hold each
    # value once and "in" is a fast membership test; lowercase makes the
    # comparison ignore uppercase and lowercase.
    subjects_taken = {rec["subject"].lower() for rec in records.values()
                      if rec["student_id"] == student_id}
    if subject.lower() in subjects_taken:
        print("  This student already has a record for this subject.")
        return

    new_record = {
        "student_id": student_id, "name": name, "program": program,
        "year_section": year_section, "subject": subject,
        "class_standing": class_standing, "exam": exam,
        "project": project, "absences": absences,
    }
    if not is_handled_class(new_record, instructor):
        print(f"  {NOT_YOUR_CLASS}")
        return

    records[entry_id] = new_record
    log_event("ADD", entry_id=entry_id)
    print("Student record added successfully.")
    show_table([(entry_id, new_record)])
    print(f"Program: {program}  Year and section: {year_section}  Subject: {subject}")


def update_grades(records, instructor):
    """Change the three grades of a record after confirmation."""
    found = find_own_record(records, instructor)
    if found is None:
        return
    entry_id, record = found

    print("Current record:")
    show_table([found])
    old_grades = (record["class_standing"], record["exam"], record["project"])
    new_grades = (ask_number("New class standing: ", GRADE_ERROR),
                  ask_number("New exam: ", GRADE_ERROR),
                  ask_number("New project: ", GRADE_ERROR))

    show_grade_change(old_grades, new_grades)
    if ask_yes_no("Apply these changes? (Yes/No): "):
        # Tuple unpacking assigns the three new values in one line.
        record["class_standing"], record["exam"], record["project"] = new_grades
        log_event("UPDATE GRADES", entry_id=entry_id,
                  gen_avg=f"{compute_gen_avg(*new_grades):.2f}")
        print("Grades updated successfully.")
        show_grade_change(old_grades, new_grades)
    else:
        print("No changes were made.")


def update_absences(records, instructor):
    """Change the absences of a record after confirmation."""
    found = find_own_record(records, instructor)
    if found is None:
        return
    entry_id, record = found

    old_absences = record["absences"]
    print(f"Current absences: {old_absences}")
    new_absences = ask_number("New absences (0-3): ", ABSENCE_ERROR,
                              kind=int, minimum=0, maximum=ABSENCE_LIMIT)
    print(f"Absences: {old_absences} -> {new_absences}")
    if ask_yes_no("Apply this change? (Yes/No): "):
        record["absences"] = new_absences
        log_event("UPDATE ABSENCES", entry_id=entry_id,
                  change=f"{old_absences}->{new_absences}")
        print("Absences updated successfully.")
    else:
        print("No changes were made.")


def remove_record(records, instructor):
    """Delete a record after confirmation."""
    found = find_own_record(records, instructor)
    if found is None:
        return
    entry_id, _ = found

    show_table([found])
    if ask_yes_no("Remove this record? (Yes/No): "):
        del records[entry_id]
        log_event("REMOVE", entry_id=entry_id)
        print("Record removed.")
    else:
        print("No changes were made.")


def search_records(records, instructor, search_text):
    """Return the class records whose name contains the text (ignoring case)."""
    needle = search_text.lower()
    return [(entry_id, record) for entry_id, record in class_records(records, instructor)
            if needle in record["name"].lower()]


def find_at_risk(records, instructor):
    """Return the class records of students who are at risk.

    At risk means the status is not "Passing": gen_avg below 75 or
    absences of 3 or more (see the design document, Status rules).
    """
    return [(entry_id, record) for entry_id, record in class_records(records, instructor)
            if get_status(record_gen_avg(record), record["absences"]) != "Passing"]


# ======================================================================
# MENUS AND MAIN
# ======================================================================
def student_menu(student_records):
    """Menu loop for a logged-in student, until Logout."""
    while True:
        print_menu("STUDENT MENU", STUDENT_MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            view_student_profile(student_records)
        elif choice == "2":
            view_all_subjects(student_records)
        elif choice == "3":
            subject = ask_matching("Subject: ", SUBJECT_PATTERN, SUBJECT_ERROR)
            matches = [record for _, record in student_records
                       if record["subject"].lower() == subject.lower()]
            if matches:
                view_one_subject(matches[0])
            else:
                print("  Subject not found.")
        elif choice == "4":
            view_attendance_summary(student_records)
        elif choice == "5":
            print("You have been logged out.")
            return
        else:
            print(f"  {INVALID_CHOICE}")


def instructor_menu(records, instructor):
    """Menu loop for a logged-in instructor, until Save and logout."""
    while True:
        print_menu("INSTRUCTOR MENU", INSTRUCTOR_MENU)
        choice = input("Choose: ").strip()
        if choice == "1":
            view_instructor_profile(instructor)
        elif choice == "2":
            show_table(class_records(records, instructor))
        elif choice == "3":
            update_grades(records, instructor)
        elif choice == "4":
            update_absences(records, instructor)
        elif choice == "5":
            add_record(records, instructor)
        elif choice == "6":
            remove_record(records, instructor)
        elif choice == "7":
            at_risk = find_at_risk(records, instructor)
            if at_risk:
                show_table(at_risk)
            else:
                print("No students at risk.")
        elif choice == "8":
            switch_class(instructor)
        elif choice == "9":
            search_text = " ".join(input("Search name: ").split())
            show_table(search_records(records, instructor, search_text))
        elif choice == "10":
            show_report(records, instructor)
        elif choice == "11":
            # Only log out if the save worked, so changes are never lost silently.
            if save_records(records):
                log_event("SAVE", saved=len(records))
                print("Records saved. You have been logged out.")
                return
        else:
            print(f"  {INVALID_CHOICE}")


def main():
    """Load the data, run the main menu loop, and save on exit."""
    print("Loading records...")
    records = load_records()
    log_event("START", loaded=len(records))
    running = True
    try:
        while running:
            print_menu("GRADES AND ATTENDANCE TRACKER", MAIN_MENU)
            choice = input("Choose: ").strip()
            if choice == "1":
                role = input("I am a (Student/Instructor): ").strip().lower()
                if role == "student":
                    student_records = student_login(records)
                    if student_records:
                        print(f"Welcome, {student_records[0][1]['name']}!")
                        student_menu(student_records)
                    else:
                        print("  Student ID, name, program, and year and section "
                              "do not match any record.")
                elif role == "instructor":
                    instructor = instructor_login()
                    if instructor is not None:
                        print(f"Welcome, {instructor['name']}!")
                        instructor_menu(records, instructor)
                    else:
                        print("  Invalid CSPC email.")
                else:
                    print("  Invalid role. Please choose between Student or Instructor.")
            elif choice == "2":
                if save_records(records):
                    log_event("EXIT", saved=len(records))
                    print("Records saved. Thank you for using the system.")
                    running = False
            else:
                print(f"  {INVALID_CHOICE}")
    except (EOFError, KeyboardInterrupt):
        # Ctrl+C or a closed input stream: save instead of crashing or
        # losing the changes made so far.
        print("\nInput closed. Saving your records before exiting...")
        if save_records(records):
            log_event("EXIT", saved=len(records))


if __name__ == "__main__":
    main()