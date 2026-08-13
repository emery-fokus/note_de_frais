from dotenv import load_dotenv
import os
import base64
import json
from groq import Groq
class NoteDeFrais:
    def __init__(self):
        load_dotenv()
        self.GROQ_API_KEY = os.getenv("GROQ_API_KEY")
        self.client_groq = Groq(api_key=self.GROQ_API_KEY)
        with open("context.txt", "r", encoding="utf-8") as f:
            self.context = f.read()
        with open("prompts.txt", "r", encoding="utf-8") as f:
            self.prompts = f.read()

    def extract_from_bytes(self, image_bytes, media_type):
        image_base64 = base64.b64encode(image_bytes).decode("utf-8")
        reponse = self.client_groq.chat.completions.create(
            model="qwen/qwen3.6-27b",
            reasoning_format="hidden",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": self.context},
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": self.prompts},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:{media_type};base64,{image_base64}"},
                        },
                    ],
                },
            ],
        )
        texte_genere = reponse.choices[0].message.content
        resultat = json.loads(texte_genere)
        return resultat
    
    








        

    


       
           
       
        




     

