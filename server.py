

1) מבנה קבצים מוצע
project/
├─ main.py
├─ string_ops.py
├─ data/
│  └─ (הקובץ letter_counts.json ייווצר כאן)
└─ .venv/   (אם יצרת סביבה וירטואלית)
2) string_ops.py
שמור בקובץ בשם string_ops.py.

# string_ops.py
from typing import Dict
from collections import Counter
from pathlib import Path
import json

def reverse_str(s: str) -> str:
    """הופך את סדר התווים במחרוזת."""
    return s[::-1]

def to_upper(s: str) -> str:
    """ממיר לאותיות גדולות."""
    return s.upper()

def remove_vowels(s: str) -> str:
    """מסיר תנועות: A, E, I, O, U וגרסאות קטנות שלהן."""
    vowels = set("aeiouAEIOU")
    return "".join(ch for ch in s if ch not in vowels)

def remove_every_third(s: str) -> str:
    """
    מוחק כל תו בעמדה שמתחלקת ב-3 לפי ספירת עמדות החל מ-1:
    כלומר מימצא את התווים בעמדות 3,6,9,... ומוחק אותם.
    מחזיר את המחרוזת לאחר המחיקה.
    """
    # index מתחיל ב-0 -> עמדות 3,6,9 הן אינדקסים 2,5,8 -> כלומר אינדקסים where (i+1) % 3 == 0
    result = "".join(ch for i, ch in enumerate(s) if (i + 1) % 3 != 0)
    return result

def letter_counts_map(s: str) -> Dict[str, int]:
    """
    סופר תווים. מנרמל לאותיות קטנות.
    מחזיר מיפוי {character: count}
    """
    normalized = s.lower()
    counter = Counter(normalized)
    # אפשר להחזיר רק תווים שמופיעים (כפי בדוגמה), לא לאפס עבור כל האותיות
    # אבל אם רוצים לכלול גם תווים שלא מופיעים - צריך להגדיר סט של תווים מראש.
    return dict(counter)

def save_letter_counts_to_file(counts: Dict[str, int], dest_path: Path) -> Path:
    """
    שומר את המפה כ־JSON בקובץ dest_path. מחזיר את הנתיב לשמירה כ-Path.
    """
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    with dest_path.open("w", encoding="utf-8") as f:
        json.dump(counts, f, ensure_ascii=False, indent=2)
    return dest_path
3) main.py — כל ה־ENDPOINTS בקובץ אחד (FastAPI)
שמור בקובץ בשם main.py. הפעל את השרת עם uvicorn main:app --reload.

# main.py
from fastapi import FastAPI, HTTPException, Body, Query, Path
from pydantic import BaseModel
from pathlib import Path
from typing import Dict

from string_ops import (
    reverse_str, to_upper, remove_vowels,
    remove_every_third, letter_counts_map, save_letter_counts_to_file
)

app = FastAPI(title="String Ops API")

# מודל לבקשות POST שמכילות JSON עם שדה text
class TextIn(BaseModel):
    text: str

# ---------- 1) /reverse (GET, query param) ----------
@app.get("/reverse")
def endpoint_reverse(text: str = Query(..., description="המחרוזת להפיכה")):
    """
    GET /reverse?text=...
    מחזיר: { "original": "...", "reversed_text": "..." }
    """
    original = text
    reversed_text = reverse_str(original)
    return {"original": original, "reversed_text": reversed_text}

# ---------- 2) /uppercase/{text} (GET, path param) ----------
@app.get("/uppercase/{text}")
def endpoint_uppercase(text: str = Path(..., description="המחרוזת להמרה לאותיות גדולות")):
    """
    GET /uppercase/{text}
    מחזיר: { "original": "...", "uppercased": "..." }
    """
    original = text
    uppercased = to_upper(original)
    return {"original": original, "uppercased": uppercased}

# ---------- 3) /remove-vowels (POST, body JSON) ----------
@app.post("/remove-vowels")
def endpoint_remove_vowels(payload: TextIn):
    """
    POST /remove-vowels
    BODY: { "text": "..." }
    RETURN: { "original": "...", "without_vowels": "..." }
    """
    original = payload.text
    without_vowels = remove_vowels(original)
    return {"original": original, "without_vowels": without_vowels}

# ---------- 4) /remove-every-third (POST, body JSON) ----------
@app.post("/remove-every-third")
def endpoint_remove_every_third(payload: TextIn):
    """
    POST /remove-every-third
    BODY: { "text": "..." }
    RETURN: { "original": "...", "result": "..." }
    """
    original = payload.text
    result = remove_every_third(original)
    return {"original": original, "result": result}

# ---------- 5) /letter-counts (POST, body JSON) ----------
@app.post("/letter-counts")
def endpoint_letter_counts(payload: TextIn):
    """
    POST /letter-counts
    BODY: { "text": "..." }
    RETURN:
    {
      "original": "...",
      "counts": { "a": 1, "b": 0, ... }  # רק תווים שמופיעים להחזיר אותם
      "saved_to": "data/letter_counts.json"
    }
    """
    original = payload.text
    counts = letter_counts_map(original)

    # נתיב לשמירת הקובץ
    dest = Path("data") / "letter_counts.json"
    save_path = save_letter_counts_to_file(counts, dest)

    return {"original": original, "counts": counts, "saved_to": str(save_path)}
4) הוראות התקנה והרצה (קצרות)
צרו סביבה וירטואלית:

python3 -m venv .venv
# Linux/Mac:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
התקינו:

pip install fastapi uvicorn
# או: pip install "fastapi[standard]"
הריצו:

uvicorn main:app --reload
# השרת יאזין בדרך כלל על http://127.0.0.1:8000
5) דוגמאות curl לבדיקות (בדיקות ידניות כפי שביקשת)
Reverse:

curl -s "http://127.0.0.1:8000/reverse?text=moshe"
# תשובה:
# { "original": "moshe", "reversed_text": "ehsom" }
Uppercase:

curl -s "http://127.0.0.1:8000/uppercase/HelloWorld"
# תשובה:
# { "original": "HelloWorld", "uppercased": "HELLOWORLD" }
Remove vowels:

curl -s -X POST "http://127.0.0.1:8000/remove-vowels" -H "Content-Type: application/json" -d '{"text":"Hello World"}'
# תשובה:
# { "original": "Hello World", "without_vowels": "Hll Wrld" }
Remove every third:
(ספירה מתחילה מ־1 — תו בעמדה 3,6,9... יוסר)

curl -s -X POST "http://127.0.0.1:8000/remove-every-third" -H "Content-Type: application/json" -d '{"text":"123456789"}'
# מקור: "123456789"
# תוצאה: מחזיר את "12 45 78" בלי התווים בעמדות 3,6,9
# בפועל: { "original": "123456789", "result": "124578" }
Letter counts (ושמירה לקובץ data/letter_counts.json):

curl -s -X POST "http://127.0.0.1:8000/letter-counts" -H "Content-Type: application/json" -d '{"text":"Mississippi"}'
# תשובה (דוגמה):
# {
#  "original": "Mississippi",
#  "counts": {"m":1,"i":4,"s":4,"p":2},
#  "saved_to": "data/letter_counts.json"
# }
# ו־data/letter_counts.json ייווצר/יעודכן בהתאם.
