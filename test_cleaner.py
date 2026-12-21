
from app.services.text_cleaner import clean_text

sample_text = """
   Employee     Policy


Employees must follow company rules.



   Leave policy    allows 12 days.
"""

cleaned = clean_text(sample_text)

print("CLEANED TEXT:")
print(cleaned)
