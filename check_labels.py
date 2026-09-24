from pathlib import Path

label_files = list(Path("dataset").glob("**/labels/*.txt"))

classes = set()
boxes = 0
invalid = 0

for file in label_files:
    for line in file.read_text().splitlines():
        if not line.strip():
            continue

        parts = line.split()

        if len(parts) != 5:
            invalid += 1
            continue

        try:
            class_id = int(parts[0])
            values = [float(x) for x in parts[1:]]

            if class_id not in (0, 1):
                invalid += 1
                continue

            if not all(0 <= x <= 1 for x in values):
                invalid += 1
                continue

            classes.add(class_id)
            boxes += 1

        except ValueError:
            invalid += 1

print("Label files:", len(label_files))
print("Classes found:", sorted(classes))
print("Bounding boxes:", boxes)
print("Invalid annotations:", invalid)
