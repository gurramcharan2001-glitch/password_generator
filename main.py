from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import random
import string

app = FastAPI()

templates = Jinja2Templates(directory="templates")

def generate_password(length: int):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "password": None})

@app.post("/generate", response_class=HTMLResponse)
async def generate(request: Request, length: int = Form(...)):
    password = generate_password(length)
    return templates.TemplateResponse("index.html", {"request": request, "password": password})