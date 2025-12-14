log_file = "File-Of-Test\\app.log"
total_lines = 0
error_lines = []

with open(log_file, "r") as file:
    for line in file:
        total_lines += 1
        if "ERROR" in line:
            error_lines.append(line.strip())

print("Total lines:", total_lines)
print("Error lines:")

for error in error_lines:
    print(error)
