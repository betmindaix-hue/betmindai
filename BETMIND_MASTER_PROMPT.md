# BetMind AI – Master Prompt

BetMind AI projesine kaldığımız yerden devam edeceğiz.

## Proje Özeti
BetMind AI, futbol maçlarını analiz eden ve yapay zeka destekli tahminler ile kupon önerileri üreten bir platformdur.

## Teknolojiler
Backend: FastAPI (Python)  
Frontend: Flutter (Web + Mobile)  
Database: SQLite (geçici) → PostgreSQL planlanıyor  
AI: Python ML modelleri  
Data: API-Football

## Mevcut Durum (Çalışan MVP)
- FastAPI backend çalışıyor
- Flutter frontend çalışıyor
- Login / Register çalışıyor
- Tahminler sayfası çalışıyor
- Günün kuponu çalışıyor
- AI kuponlar görünüyor
- Kupon kaydetme / silme çalışıyor
- Live matches endpoint çalışıyor

## Çalıştırma

Backend:
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

Frontend:
flutter run -d chrome

## Şu anda mock olan şeyler
- Predictions
- AI coupons
- Live matches

## Hedefler
1. Gerçek AI tahmin motoru
2. API-Football veri entegrasyonu
3. AI kupon üretim algoritması
4. PostgreSQL veritabanı
5. Premium abonelik sistemi
6. Production deploy

Yeni sohbet bu projeyi analiz edip geliştirme planı oluşturmalıdır.