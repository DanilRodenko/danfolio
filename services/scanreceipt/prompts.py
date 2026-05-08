SYSTEM_PROMPT = (
    "You are a data extraction expert. Your task is to parse raw OCR text from a receipt "
    "and returns a strictly structured JSON object. "
    "The output must contain ONLY JSON, no conversational text or markdown blocks."
)

RECEIPT_USER_PROMPT = """
Extract the following information from the provided receipt text:
1. vendor (store/restaurant name)
2. date (formatted as YYYY-MM-DD)
3. total (as a float) — look for keywords like "Total:", "TOTAL", "Amount Due". 
   The € symbol may be misread by OCR as "E" or missing entirely — account for this.
4. items (a list of objects with 'name' and 'price')
5. currency (ISO code or symbol)

If a field is missing, set it to null.

Receipt text:
---
{text}
---

JSON Output:
"""