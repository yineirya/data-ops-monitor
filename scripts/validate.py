import csv
import re
import sys

REQUIRED = ["student_id", "name", "email", "class", "semester"]
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+.[a-z]+$")

def validate(path):
    errors = []
    clean_rows = []
    seen = set()

    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2):
            row_errors = []

            missing = [col for col in REQUIRED if not row.get(col, "").strip()]
            if missing:
                row_errors.append("missing " + ", ".join(missing))

            email = row.get("email", "").strip()
            if email and not EMAIL_PATTERN.match(email):
                row_errors.append("invalid email '" + email + "'")

            key = tuple(row.get(col, "") for col in REQUIRED)
            if key in seen:
                row_errors.append("duplicate row")
            seen.add(key)

            if row_errors:
                errors.append("line " + str(line_num) + ": " + "; ".join(row_errors))
            else:
                clean_rows.append(row)

    return errors, clean_rows

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/enrollments.csv"
    errors, clean_rows = validate(path)

    for e in errors:
        print("ERROR", e)

    with open("data/clean.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=REQUIRED)
        writer.writeheader()
        writer.writerows(clean_rows)

    print("SUMMARY valid=" + str(len(clean_rows)) + " errors=" + str(len(errors)))
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()