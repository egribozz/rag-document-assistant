from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel


# Cevabın şekli: hangi alanlar, hangi tipte
class Terim(BaseModel):
    ad: str
    tanim: str
    ornek_kullanim: str          # metin tipi


load_dotenv()
client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Lehim terimini açıkla.",
    response_format={
        "type": "text",
        "mime_type": "application/json",   # "JSON ver"
        "schema": Terim.model_json_schema(),  # hangi şekil?
    },
)

# Gelen JSON metnini kontrol edip Python nesnesine çevir
sonuc = Terim.model_validate_json(interaction.output_text)

print(sonuc)
print(sonuc.tanim)                  # sadece tanımı yazdır