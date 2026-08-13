import os
from dotenv import load_dotenv
load_dotenv()  # doit s'exécuter avant "import cloudinary" pour que CLOUDINARY_URL soit lu automatiquement

import gspread #pour interagir avec googlesheet
from google.oauth2.service_account import Credentials # gere l'identification avec mon sheet
import cloudinary # pour gérer l'url de l'image
import cloudinary.uploader
from datetime import datetime

class GoogleSheetsClient:
    def __init__(self):
        self.chemin_fichier_json = os.getenv("CHEMIN_FICHIER_JSON")
        self.id_google_sheet = os.getenv("ID_GOOGLE_SHEET")
        self.permissions = ["https://www.googleapis.com/auth/spreadsheets"]
        self.identifiants = Credentials.from_service_account_file(
            self.chemin_fichier_json,
            scopes=self.permissions,
        )
        self.client_gspread = gspread.authorize(self.identifiants)
        self.document = self.client_gspread.open_by_key(self.id_google_sheet)
        self.feuille = self.document.worksheet("Feuille 1")

    def upload_image(self, image_bytes):
        resultat = cloudinary.uploader.upload(image_bytes)
        return resultat["secure_url"]

    def add_expense(self, data):
        horodatage = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        data_extraire = [
            horodatage,
            data.get("type_document", ""),
            data.get("fournisseur", ""),

            data.get("date", ""),

            data.get("montant_ttc", ""),

            data.get("tva", ""),

            data.get("devise", ""),

            data.get("description", ""),

            data.get("confiance", ""),

            data.get("image_url", ""),

        ]

        self.feuille.append_row(data_extraire)

            

        











        



























        

                                

                    








