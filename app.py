
import re

file = open("emails.txt", "r")

text = file.read()

pattern = r'\w+[\w.]*@\w+\.\w+'

emails = re.findall(pattern, text)

print("Email Addresses Found:")

for email in emails:
    print(email)

file.close()
