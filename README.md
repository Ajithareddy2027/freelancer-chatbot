# Freelancer Rate and Proposal Chatbot

## Project Overview
Freelancer Rate and Proposal Chatbot is a Streamlit-based AI assistant that helps freelancers set competitive pricing, understand client expectations, generate professional proposals, and identify red flags in client requests.

## Features
- Rate recommendation engine using a structured knowledge base
- Experience-based pricing guidance for beginner, intermediate, and expert tiers
- Proposal generation with Gemini AI and editable output
- Copy-to-clipboard functionality for final proposals
- Client expectation and red flag guidance per service
- Built with Streamlit, Python, and Google Gemini API

## Architecture Diagram
```
Streamlit UI -> app.py
  ├─ Rate engine -> rate_engine.py -> data/rates.json
  ├─ Proposal engine -> proposal_engine.py -> data/proposal_templates.json -> Gemini API
  └─ Shared loader -> chatbot.py
```

## Installation Steps
1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies from `requirements.txt`.

## Environment Setup
1. Copy `.env.example` to `.env`.
2. Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

## Running Locally
1. Activate your virtual environment.
2. Run:

```bash
streamlit run app.py
```

3. Open the local Streamlit URL shown in the terminal.

## Deployment Guide
1. Push the repository to GitHub.
2. Connect the repository to Streamlit Cloud.
3. Add the `GEMINI_API_KEY` secret in Streamlit Cloud settings.
4. Configure the app to launch `app.py`.

## Screenshots
_Add screenshots after deployment or local run._

## Future Enhancements
- Add multi-language support
- Persist chat history using a database
- Add a pricing calculator for hourly vs project rates
- Support downloadable proposal PDF exports
- Add a service comparison dashboard

## Team Members
- AI Engineer: Freelancer Rate and Proposal Chatbot
- Product Design: AI-driven freelancing assistance
