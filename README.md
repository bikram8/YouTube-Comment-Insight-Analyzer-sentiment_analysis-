# YouTube Comment Insight Analyzer(sentiment_analysis)

# Project Demonstration Video

[Watch Project Demo Video](https://drive.google.com/file/d/1dkvvZ70ngJJn89EKPn2abP4vbF-rP-Me/view?usp=drive_link)

## Introduction

YouTube Comment Insight Analyzer is a web-based sentiment analysis application that automatically collects comments from YouTube videos and classifies them into positive and negative sentiments using Natural Language Processing (NLP).

The project combines:
- Web scraping
- Sentiment analysis
- Flask web development
- Dashboard UI design
- NLP-based text classification

The application provides an interactive dashboard where users can paste a YouTube video link and instantly view audience sentiment based on recent comments.

This project is designed for:
- Students learning NLP and AI concepts
- Developers exploring Flask applications
- Content creators analyzing audience feedback
- Researchers studying public opinion
- Portfolio and academic demonstrations

---

# Project Objective

The main objective of this project is to build a system capable of:

1. Collecting comments dynamically from YouTube videos
2. Performing sentiment analysis on comments
3. Separating comments into positive and negative categories
4. Displaying the results inside a modern dashboard interface
5. Providing a real-world implementation of NLP concepts

---

# Key Features

## 1. Dynamic YouTube Comment Scraping

The system automatically:
- Opens YouTube videos
- Scrolls through comment sections
- Loads recent comments dynamically
- Extracts usernames and comment text

The scraping process is optimized to fetch approximately the latest 500 comments to reduce execution time and improve performance.

---

## 2. Sentiment Analysis using NLP

The project uses:
- NLTK
- VADER Sentiment Analyzer

to analyze comment sentiments.

Comments are classified into:
- Positive
- Negative
- Neutral

based on sentiment scores.

---

## 3. Interactive Dashboard UI

The application interface includes:
- Modern dark-themed design
- Responsive layout
- Animated loading screen
- Split-screen sentiment visualization
- Attractive cards and tables
- Real-time status display

---

## 4. Loading Animation

During scraping and analysis:
- An animated loading spinner is displayed
- Users are informed that comment fetching is in progress
- Improves overall user experience

---

# Technologies Used

## Frontend Technologies

- HTML5
- CSS3
- JavaScript

These technologies are used to create:
- Dashboard layout
- Responsive interface
- User interaction
- Styling and animations

---

## Backend Technologies

### Python
Python is the core programming language used for:
- Web scraping
- Sentiment analysis
- Data processing
- Backend logic

### Flask
Flask is used as the web framework to:
- Handle routing
- Connect frontend and backend
- Process form requests
- Render webpages dynamically

---

# Python Libraries Used

## 1. Selenium

Selenium is a browser automation library.

It is used to:
- Open YouTube automatically
- Scroll through comments
- Interact with dynamic webpage elements
- Extract comment data

Selenium is important because YouTube comments load dynamically using JavaScript.

---

## 2. Pandas

Pandas is used for:
- Reading CSV files
- Processing comment datasets
- Managing structured tabular data

---

## 3. NLTK

NLTK (Natural Language Toolkit) is used for:
- Natural Language Processing
- Sentiment analysis

---

## 4. VADER Sentiment Analyzer

VADER is a lexicon-based sentiment analysis model included in NLTK.

It calculates sentiment scores for text and classifies comments into:
- Positive
- Negative
- Neutral

based on compound sentiment score.

---

## 5. WebDriver Manager

WebDriver Manager automatically:
- Downloads ChromeDriver
- Manages browser driver versions

This removes the need for manual ChromeDriver installation.

---

# Working Procedure

The project workflow is as follows:

## Step 1 — User Input

The user enters:
- YouTube video URL

inside the dashboard input field.

---

## Step 2 — Selenium Opens YouTube

Selenium launches Chrome browser automatically and opens the provided YouTube video.

---

## Step 3 — Dynamic Comment Loading

The application:
- Scrolls through the comment section
- Loads recent comments dynamically
- Fetches approximately 500 latest comments

---

## Step 4 — Comment Extraction

The scraper collects:
- Username
- Comment text

from the webpage.

---

## Step 5 — Data Storage

Collected comments are temporarily stored inside CSV files.

Generated files include:
- comments.csv
- Full Comments.csv
- Positive Comments.csv
- Negative Comments.csv

---

## Step 6 — Sentiment Analysis

VADER analyzes each comment and calculates:
- Positive score
- Negative score
- Neutral score
- Compound score

Classification logic:
- Positive → compound >= 0.05
- Negative → compound <= -0.05
- Neutral → otherwise

---

## Step 7 — Dashboard Display

The final results are displayed on the webpage including:
- Total comments
- Positive comment count
- Negative comment count
- Positive comment table
- Negative comment table

---

# Performance Optimization

Initially, the project attempted to scrape all comments which caused:
- Very long loading times
- Browser lag
- Slow response

The project was optimized by:
- Limiting scraping to latest comments
- Reducing unnecessary scrolling
- Improving Selenium waits
- Optimizing frontend responsiveness

---

# Project Structure

```bash
project/

│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── main.py
├── pyfile_web_scraping.py
├── sentiment_analysis_youtube_comments.py
├── requirements.txt
└── README.md