from dotenv import load_dotenv
from google import genai

# 1) .env dosyasındaki anahtarı programa yükle
load_dotenv()

# 2) Gemini'ye bağlanan nesne (anahtarı kendisi bulur)
client = genai.Client()

# 3) Soruyu gönder
interaction = client.interactions.create(
    model="gemini-3.8-flash",
    input="Bana lehim nedir tek cümle ile açıkla",
)

# 4) Cevabı ekrana yaz
print(interaction.output_text)