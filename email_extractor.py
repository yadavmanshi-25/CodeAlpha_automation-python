import re

# Read text from input file
file = open("input.txt", "r")
text = file.read()
file.close()

# Find all email addresses
emails = re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', text)

# Save emails to output file
output = open("emails.txt", "w")

for email in emails:
    output.write(email + "\n")

output.close()

print("Email addresses extracted successfully!")
