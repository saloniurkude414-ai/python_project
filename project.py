import re

filename = input("Enter python file name: ")

try:
    total_lines = 0
    total_comments = 0
    total_functions = 0
    bad_names = []

    snake_case = r'^[a-z]+(_[a-z]+)*$'

    with open(filename, 'r') as f:
        for line in f:
            total_lines += 1
            line_strip = line.strip()

            if line_strip.startswith("#"):
                total_comments += 1

            if line_strip.startswith("def "):
                total_functions += 1
                name = re.findall(r'def\s+([a-zA-Z0-9_]+)', line_strip)

                if name:
                    if not re.match(snake_case, name[0]):
                        bad_names.append(name[0])

    print("\nCode Quality Report")
    print("Lines:", total_lines)
    print("Comments:", total_comments)
    print("Functions:", total_functions)

    if bad_names:
        print("Wrong names:", bad_names)
    else:
        print("All names correct")

except FileNotFoundError:
    print("File not found. Write correct file name with .py")