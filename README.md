# EduTutor AI: Personalized Learning with Generative AI & LMS Integration

## Overview
EduTutor AI is an AI-powered personalized education platform that provides dynamic quiz generation, student evaluation, Google Classroom integration, and real-time feedback—all powered by IBM Watsonx and Granite foundation models. This repository contains code, documentation, presentation, and sample outputs to run and evaluate the system locally.

## Structure
- milestone1..milestone6: Code for each milestone
- dataset/: contains `personalized_learning_dataset.csv` (uploaded)
- docs/: project documentation and PPT
- outputs/: sample output CSVs and logs

## Quick Start
1. Create virtual env and install requirements:
```
pip install -r requirements.txt
```
2. Create a `.env` file in project root with keys:
```
IBM_API_KEY=YOUR_IBM_KEY
IBM_URL=https://us-south.ml.cloud.ibm.com
PINECONE_API_KEY=YOUR_PINECONE_KEY
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```
3. Run Streamlit UI:
```
streamlit run milestone6/streamlit_ui.py
```

## Notes
- IBM Watsonx and Pinecone integrations are included; if you do not have credentials the code falls back to simulated mode.
- Google Classroom code demonstrates API usage and requires OAuth credentials.
