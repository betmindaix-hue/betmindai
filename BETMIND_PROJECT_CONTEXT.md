# BetMind AI – Project Context

## Proje Amacı
BetMind AI, futbol maçlarını analiz ederek kullanıcıya:
- maç tahmini
- risk analizi
- kupon önerisi
sunmayı amaçlar.

## Proje Klasör Yapısı

betmind-ai
│
├── backend
├── mobile_app
│   └── betmind_mobile
├── ai_models
├── data_pipeline
└── docs

## Backend
FastAPI tabanlıdır.

Önemli endpointler:
/auth/login  
/auth/register  
/predictions/daily  
/coupons  
/live

## Frontend
Flutter kullanılıyor.

Sayfalar:
- Login
- Register
- Home
- Predictions
- Coupon
- Live
- Match Analysis

## Veri Kaynağı
API-Football kullanılacak.

## AI Model Planı
- Poisson model
- XGBoost
- Hybrid model

Tahmin türleri:
- Match result
- Over/Under
- BTTS
- Confidence score
- Risk level