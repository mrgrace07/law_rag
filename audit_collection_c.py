import json

FILE = "data/collection_c.jsonl"

bad_lines = []

with open(FILE, "r", encoding="utf-8") as f:

    for line_no, line in enumerate(f, start=1):

        try:
            json.loads(line)

        except Exception as e:

            bad_lines.append(
                (line_no, str(e))
            )

print("\nBAD LINES\n")

for line_no, err in bad_lines:

    print(
        f"Line {line_no}: {err}"
    )

print(
    f"\nTotal Bad Lines: {len(bad_lines)}"
)