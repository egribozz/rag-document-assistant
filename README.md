# rag-document-assistant

Belgeler üzerinde kaynaklı soru-cevap yapan bir asistan (RAG) projesi. Şu an ilk aşamada: LLM çağrısı ve structured output.

## Şu anki akış

```
soru -> Gemini API -> serbest metin                  (first_call.py)
soru -> Gemini API -> JSON -> Pydantic doğrulaması   (structured.py)
```

## Kurulum (Windows, Python 3.11+)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

`.env` dosyasına kendi Gemini API anahtarını yaz.

## Kullanım

```powershell
python first_call.py
python structured.py
```

## Sınırlar

- Henüz belge okuma ve arama (RAG) yok.
- Henüz otomatik test ve ölçüm sonucu yok.
