# Intent Aware Home AI (Prototype)

This is an end-to-end prototype for an intent-aware home automation system.

## What this includes
- FastAPI backend with ML inference
- Mock streaming data
- Feature engineering
- Trained ML model (RandomForest)
- Simple Next.js frontend GUI

## How to run (Backend)
```bash
pip install -r requirements.txt
python model/train.py
uvicorn api.app:app --reload
```

## How to run (Frontend)
```bash
cd frontend
npm install
npm run dev
```

Backend: http://localhost:8000  
Frontend: http://localhost:3000
