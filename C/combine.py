import os

# Output file
output_file = "all_programs.txt"

with open(output_file, "w", encoding="utf-8") as outfile:
    for filename in sorted(os.listdir(".")):
        # Skip the script itself and non-code files if needed
        if filename == "combine.py" or filename == output_file:
            continue

        outfile.write(f"\n\n--- FILE: {filename} ---\n\n")

        try:
            with open(filename, "r", encoding="utf-8") as infile:
                outfile.write(infile.read())
        except Exception as e:
            outfile.write(f"[Could not read file: {e}]")

print("Done! Open all_programs.txt")