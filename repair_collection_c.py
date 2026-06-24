import json

INPUT_FILE = "data/collection_c.jsonl"
OUTPUT_FILE = "data/collection_c_fixed.jsonl"

kept = 0
removed = 0

with open(INPUT_FILE, "r", encoding="utf-8") as fin, \
     open(OUTPUT_FILE, "w", encoding="utf-8") as fout:

    for line_no, line in enumerate(fin, start=1):

        try:
            obj = json.loads(line)

            fout.write(
                json.dumps(
                    obj,
                    ensure_ascii=False
                ) + "\n"
            )

            kept += 1

        except Exception as e:

            print(
                f"Skipping line {line_no}"
            )

            removed += 1

print("\nDone")
print("Kept   :", kept)
print("Removed:", removed)
print("Output :", OUTPUT_FILE)