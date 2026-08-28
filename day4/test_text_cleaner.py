from day4.text_cleaner import clean_text


text = """
Employee Leave Policy


Employees     receive    20 days of annual leave every year.


Employees should apply for leave through the HR portal.


"""


print("ORIGINAL TEXT")
print("=" * 50)
print(repr(text))

print("\nCLEANED TEXT")
print("=" * 50)

cleaned_text = clean_text(text)

print(cleaned_text)