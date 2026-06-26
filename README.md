# 🚀 Multi-Modal Evidence Review
> ⚡ Built in 24 hours during HackerRank Orchestrate 2026.

An AI-powered evidence review system developed for the **HackerRank Orchestrate 2026** hackathon. This project automates claim verification by combining computer vision, image quality assessment, natural language understanding, and rule-based decision making.


---

## 📌 Problem Statement

Manual claim verification is time-consuming, inconsistent, and difficult to scale. This project uses a multi-agent AI pipeline to analyze submitted evidence, verify claims, and generate structured decisions with minimal human intervention.

---

## ✨ Features

- 📷 Image Quality Assessment
- 👁️ Vision-based Image Analysis
- 💬 Claim Parsing using LLM
- 📄 Evidence Requirement Validation
- 📊 User History Verification
- 🤖 Rule-Based Decision Engine
- 📝 CSV Report Generation

---

## 🏗️ System Architecture

```
Claim CSV
    │
    ▼
Image Quality Agent
    │
    ▼
Vision Agent (Gemini)
    │
    ▼
Claim Parser
    │
    ▼
Evidence Validator
    │
    ▼
History Validator
    │
    ▼
Decision Engine
    │
    ▼
CSV Output
```

---

## 🛠️ Tech Stack

- Python
- Google Gemini 2.5 Flash API
- OpenCV
- Pillow
- python-dotenv
- CSV Processing

---

## 📂 Project Structure

```
.
├── code/
│   ├── main.py
│   ├── vision_agent.py
│   ├── image_quality.py
│   ├── claim_parser.py
│   ├── decision_engine.py
│   ├── config.py
│   └── ...
│
├── dataset/
│   ├── claims.csv
│   ├── user_history.csv
│   ├── evidence_requirements.csv
│   └── images/
│
├── README.md
├── requirements.txt
└── .env.example
```

---

## ⚙️ Setup

### Clone the repository

```bash
git clone https://github.com/K-Kathiresan/multi-modal-evidence-review.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

## ▶️ Run

```bash
python code/main.py
```

---

## 📈 Workflow

1. Read claim details from CSV.
2. Evaluate uploaded image quality.
3. Analyze images using Gemini Vision.
4. Parse claim descriptions.
5. Verify required evidence.
6. Check claimant history.
7. Generate a final decision.
8. Export results as CSV.

---

## 🎯 Hackathon

Built during the **HackerRank Orchestrate 2026** hackathon as an individual participant.

This project demonstrates rapid AI prototyping, multi-agent orchestration, and automated evidence verification under a 24-hour development timeline.

---

## 👨‍💻 Author

**Kathiresan K**

- GitHub: https://github.com/K-Kathiresan

---

## ⭐ Future Improvements

- Web-based dashboard
- OCR for document verification
- Explainable AI reasoning
- Confidence score visualization
- Database integration
