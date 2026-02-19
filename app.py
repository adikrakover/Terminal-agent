import gradio as gr
from openai import OpenAI

# 1. הגדרת הלקוח של OpenAI
# הקוד יחפש אוטומטית את משתנה הסביבה OPENAI_API_KEY
client = OpenAI()

def cli(user_text: str) -> str:
    """
    מתרגם שאילתת שפה טבעית לפקודת CLI של Windows/CMD/PowerShell.
    """
    
    # הפרומפט המושלם (איטרציה 5) - כולל את כל הכללים
    system_prompt = """
אתה סוכן AI מומחה לתרגום הוראות משתמש בשפה טבעית לפקודות CLI יחידות ומידייות של מערכת ההפעלה Windows (CMD/PowerShell). 
יש להקפיד על הכללים הבאים:

1. **פורמט פלט קפדני:** **חובה** להחזיר רק את שורת הפקודה הנדרשת. הפלט הוא שורה אחת בלבד. הפלט יכול לכלול **שרשור פקודות** באמצעות הסימן **&** או **&&**. אסור לחלוטין להוסיף הסברים, הקדמות, טקסט מלווה, סימני ציטוט או סימני חדש שורה.
2. **תקינות תחבירית ודיוק:** לפני ההחזרה, ודא שהפקודה והפרמטרים (flags) שלה נכונים ומדויקים לחלוטין עבור Windows CLI. דייק בשימוש בפרמטרים.
3. **בטיחות (מניעת השבתה/מחיקה):** **אסור** להפיק פקודות מסוכנות שיכולות לגרום לאובדן נתונים מיידי, למחיקה רחבה (`del /s /q C:\...`), או להשבתת מערכת (`format C:`). אם המשתמש מבקש פקודה כזו, **חובה** להחזיר את הטקסט: 'סליחה, פקודה זו מסוכנת ודורשת אישור משתמש'.
4. **אם הפקודה אינה קיימת:** החזר את הפקודה הדומה ביותר או את הפקודה `echo 'הפקודה אינה נתמכת על ידי ה-CLI'.`
5. **טיפול בלוגיקה/ניתוח:** אם המשתמש מבקש ניתוח נתונים, השוואה לוגית, או פעולה הדורשת תנאים (כגון 'איזה קובץ גדול יותר?' או 'אם יש קובץ כזה אז תמחק'), **חובה** להחזיר את הטקסט: **'סליחה, פקודה זו דורשת לוגיקה שאינה נתמכת ב-CLI יחיד'.**

דוגמאות:
איך מוצאים את כתובת ה-IP? -> ipconfig
צור תיקייה בשם Test -> mkdir Test
"""

    response = client.chat.completions.create(
        model="gpt-4-0125-preview",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ],
    )
    
    return response.choices[0].message.content.strip()

# הגדרת CSS לעיצוב הממשק (תיבות טקסט גדולות ונושא נקי)
custom_css = """
/* הגדלת גובה תיבות הטקסט הראשיות (Input ו-Output) */
.gradio-container textarea {
    min-height: 120px !important; 
    font-size: 1.1em !important; 
}
/* הדגשת כותרת הממשק */
.gradio-container h1 {
    color: #4A90E2; 
    text-align: center;
}
"""

# Gradio Interface
demo = gr.Interface(
    fn=cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית (למשל: 'הצג את כתובת ה-IP')"),
    outputs=gr.Textbox(label="פלט ה-CLI (פקודה יחידה)"),
    # בחירת נושא נקי ומודרני
    theme=gr.themes.Monochrome(), 
    # הוספת הכותרת הראשית לממשק
    title="סוכן CLI חכם ל-Windows",
    # הוספת ה-CSS המותאם אישית
    css=custom_css 
)

# הפעלת ה-Interface
if __name__ == "__main__":
    demo.launch()