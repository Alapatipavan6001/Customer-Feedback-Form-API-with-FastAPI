from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def read_form():
    with open("form.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return html_content

@app.post("/submit")
async def handle_form(name: str = Form(...), email: str = Form(...), feedback: str = Form(...)):
    print(f"Received data: Name={name}, Email={email}, Feedback={feedback}")
    return {
        "message": "Thank you for your feedback!",
        "name": name,
        "email": email,
        "feedback": feedback
    }

