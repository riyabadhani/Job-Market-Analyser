# WhatsApp Chat Analyser 

A web application to analyse WhatsApp group and individual chats : 
visualizing messaging patterns, activity timelines, emoji usage, and more.

---

## Features

### Group Chat Analysis
- **Member Selection** — Choose to analyse the entire group or a specific member
- **Overview Stats** — Total messages, total words, media shared, and links shared
- **Most & Least Active Users** — Ranked by message count across different timeframes
- **Monthly Timeline** — See how chat activity changes month by month
- **Daily Timeline** — Track how many messages were sent each day
- **Activity Map** — Identify the busiest days of the week and busiest months of the year
- **Emoji Analysis** — Most used emojis across the chat
- **Word Analysis** — Most frequently used words (excluding stop words)

### Individual User Analysis
All of the above filtered for a single selected member — their personal messaging patterns, activity heatmap, favourite emojis, and word usage.

---

## Tech Stack

- **Python**
- **Streamlit** — Web interface
- **Pandas** — Data processing
- **Matplotlib / Seaborn** — Visualizations
- **Regex** — WhatsApp chat parsing
- **Emoji** — Emoji extraction and analysis
---

## How to Use

1. Open WhatsApp on your phone
2. Go to any chat -> tap the three dots -> **More** → **Export Chat** → Without Media
3. Upload the exported `.txt` file to the app
4. Select **Overall** for group analysis or pick a specific member
5. Click **Show Analysis**

---
