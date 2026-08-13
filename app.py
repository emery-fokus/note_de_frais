import json

from fastapi import FastAPI, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from backend import NoteDeFrais
from sheet import GoogleSheetsClient

app = FastAPI()
expense_agent = NoteDeFrais()
sheets_client = GoogleSheetsClient()

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def index():
    return FileResponse("static/index.html")


@app.post("/analyser")
async def analyse(fichier: UploadFile = File(...)):
    image_bytes = await fichier.read()
    media_type = fichier.content_type
    resultat = expense_agent.extract_from_bytes(image_bytes, media_type)
    return resultat


@app.post("/enregistrer")
async def enregistrer(fichier: UploadFile = File(...), data: str = Form(...)):
    image_bytes = await fichier.read()
    data_dict = json.loads(data)
    image_url = sheets_client.upload_image(image_bytes)
    data_dict["image_url"] = image_url
    sheets_client.add_expense(data_dict)
    return {"status": "ok"}
