# 🎯 YouTube SEO Insight Generator

> AI-powered YouTube SEO analysis tool using **Groq (Llama 3)** + **yt-dlp** — no YouTube API key required.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Groq](https://img.shields.io/badge/Groq-Llama3-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-1.33-red?logo=streamlit)
![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 What It Does

Paste any YouTube video URL → get an instant AI-generated SEO audit with:

- **Overall SEO Score** (0–100)
- **Title / Description / Tags** individual scores with feedback
- **Top 3 actionable improvements**
- **Suggested optimized title**
- **5 new tag recommendations**

---

## 🏗️ Architecture

```
YouTube URL
     │
     ▼
┌─────────────────┐
│  yt-dlp scraper │  ← Scrapes public metadata (no API key needed)
└────────┬────────┘
         │  title, description, tags, views, likes
         ▼
┌─────────────────┐
│  Groq Analyzer  │  ← Llama3-70B via Groq API (structured prompt)
└────────┬────────┘
         │  SEO scores + suggestions
         ▼
┌─────────────────┐
│  Streamlit UI   │  ← Interactive dashboard
└─────────────────┘
```

---

## 🚀 Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/youtube-seo-insight-generator.git
cd youtube-seo-insight-generator
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Groq API key
```bash
echo "GROQ_API_KEY=gsk_your_key_here" > .env
```
> Get your free key at [console.groq.com](https://console.groq.com)

### 4. Run the app
```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## 🐳 Run with Docker

```bash
# Build
docker build -t youtube-seo-app .

# Run
docker run -p 8501:8501 -e GROQ_API_KEY=gsk_your_key_here youtube-seo-app
```

---

## 📁 Project Structure

```
youtube-seo-insight-generator/
├── app.py                 # Streamlit UI
├── youtube_scraper.py     # yt-dlp metadata fetcher
├── groq_analyzer.py       # Groq LLM prompt + response parser
├── config.py              # Logger + custom exceptions
├── requirements.txt
├── Dockerfile
├── k8s/
│   ├── deployment.yaml    # Kubernetes deployment
│   └── secret.yaml        # API key secret
├── Jenkinsfile            # CI/CD pipeline
└── .env.example
```

---

## 🧠 AI Prompt Engineering

The Groq analyzer uses a **structured output prompt** with `llama3-70b-8192`:

- Temperature: `0.3` (consistent, reliable analysis)
- Structured key-value response format for easy parsing
- Covers: title optimization, description length, tag relevance, engagement metrics

---

## ⚙️ Tech Stack

| Layer | Technology |
|---|---|
| AI Model | Groq — Llama 3 70B |
| Metadata Scraping | yt-dlp |
| UI | Streamlit |
| Containerization | Docker |
| Orchestration | Kubernetes (k8s/) |
| CI/CD | Jenkins |
| Language | Python 3.11 |

---

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key (required) |

---

## 📊 Sample Output

```
Overall SEO Score: 74/100

Title Score:       82/100  →  "Good use of keywords, consider adding year"
Description Score: 61/100  →  "Too short, missing timestamps and CTA"
Tags Score:        79/100  →  "Relevant tags but missing long-tail keywords"

Top 3 Improvements:
1. Add timestamps in description to improve watch time
2. Include primary keyword in first 3 words of title
3. Add 5–10 long-tail tag variations

Suggested Title: "YouTube SEO in 2024: How to Rank #1 (Step-by-Step)"
Suggested Tags:  youtube seo, rank youtube videos, youtube algorithm, video seo, youtube growth
```

---

## 🛣️ Roadmap

- [ ] FastAPI backend (REST API layer)
- [ ] Batch URL analysis
- [ ] Historical score tracking with PostgreSQL
- [ ] Competitor video comparison
- [ ] Export report as PDF

---

## 🤝 Contributing

Pull requests are welcome! Please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT](LICENSE)

---

## 👨‍💻 Author

**Your Name**  
[GitHub](https://github.com/yourusername) • [LinkedIn](https://linkedin.com/in/yourprofile)
