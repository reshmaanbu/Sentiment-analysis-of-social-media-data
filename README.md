# Sentiment Analysis of Social Media Data using Flask & NLP

 📌 Overview

This project presents a comprehensive sentiment analysis system designed to process and analyze social media data. It leverages Natural Language Processing (NLP) techniques and an interactive Flask-based dashboard to extract insights such as sentiment distribution, temporal trends, user engagement, and keyword patterns.

The system is built to handle structured datasets and dynamically update visual analytics based on user-uploaded data, making it suitable for exploratory data analysis and decision support.

---

 🎯 Objectives

* Perform sentiment classification on social media text data
* Analyze temporal trends in sentiment (hour-wise patterns)
* Identify frequently used words across different sentiment classes
* Measure user engagement through likes and retweets
* Provide an interactive and dynamic visualization dashboard

---

 🚀 Key Features

* 📂 **Dynamic Dataset Upload**
  Users can upload CSV files and instantly update analytics

* 📊 **Interactive Dashboard**
  Multiple visualization pages including:

  * Sentiment distribution
  * Hourly sentiment trends
  * Word frequency analysis
  * User engagement insights

* 🔍 **Text Processing & Normalization**
  Cleans and standardizes sentiment labels for consistency

* 🌍 **Geographical Sentiment Analysis** *(Optional)*
  Country-wise sentiment mapping if dataset includes location data

* 💬 **Top Keywords Extraction**
  Identifies most frequent words per sentiment category

* 📈 **User Engagement Analysis**
  Highlights top users based on likes and activity

---

 🛠️ Technology Stack

### Backend

* Python
* Flask (Web Framework)
* Pandas (Data Processing)

### Frontend

* HTML
* CSS
* JavaScript
* Chart.js (Data Visualization)

### Data & ML

* CSV-based dataset
* Pre-trained model (`model.pkl`) *(optional integration)*
* NLP preprocessing techniques

---

 🏗️ System Architecture

The system follows a modular architecture:

1. **User Interface (Frontend)**

   * Accepts dataset uploads
   * Displays visualizations

2. **Flask Backend**

   * Handles routing and API endpoints
   * Processes uploaded datasets
   * Performs aggregation and analysis

3. **Data Processing Layer**

   * Cleans dataset
   * Normalizes sentiment values
   * Groups and aggregates data

4. **Visualization Layer**

   * Converts processed data into JSON
   * Renders charts dynamically

---

 🔄 Workflow

1. User uploads dataset via web interface
2. Flask server validates and loads dataset
3. Data is cleaned and required columns are verified
4. Backend APIs compute:

   * Sentiment counts
   * Hourly trends
   * Word frequencies
   * Engagement metrics
5. Results are sent to frontend
6. Charts update dynamically in dashboard

---

 📂 Project Structure

```id="v6t5ps"
project/
│── app.py                  # Main Flask application
│── model.pkl              # Trained ML model (optional)
│── sentimentdataset.csv   # Default dataset
│── uploads/               # Uploaded datasets
│── templates/             # HTML templates
│── static/                # CSS, JS, assets
│── Untitled1.ipynb        # Model training / analysis notebook
```

---

 ⚙️ Installation & Setup

### Prerequisites

* Python 3.x
* pip

### Steps

1. Clone the repository

```id="5j9h9n"
git clone https://github.com/your-username/your-repo.git
```

2. Navigate to project directory

```id="z2y9a2"
cd your-repo
```

3. Install dependencies

```id="9g4o1f"
pip install -r requirements.txt
```

4. Run the Flask application

```id="jv1v9q"
python app.py
```

5. Open in browser

```id="5zn1b1"
http://127.0.0.1:5000
```

---

 📊 Dataset Requirements

The system expects a CSV file with the following columns:

| Column    | Description                           |
| --------- | ------------------------------------- |
| Text      | Social media content                  |
| Sentiment | Label (positive / negative / neutral) |
| Likes     | Number of likes                       |
| Retweets  | Number of shares                      |
| Hour      | Posting hour                          |
| User      | Username                              |
| Country   | (Optional) Location data              |

---

 🧠 Core Functionalities

### 1. Sentiment Analysis

Processes and categorizes text into sentiment classes and computes distribution.

### 2. Temporal Analysis

Groups sentiment data based on time to identify behavioral trends.

### 3. Word Frequency Analysis

Extracts frequently occurring words (excluding short tokens) to highlight dominant themes.

### 4. Engagement Analysis

Ranks users based on total likes and activity.

---

 ⚠️ Limitations

* Relies on pre-labeled sentiment in dataset (limited real-time prediction)
* Basic NLP preprocessing (no deep contextual understanding)
* No live API integration (static dataset only)

---

 🔮 Future Enhancements

* Integration with real-time APIs (Twitter, Reddit)
* Advanced NLP models (BERT, Transformers)
* Automated sentiment prediction using trained models
* User authentication and personalized dashboards
* Deployment on cloud platforms (AWS, Heroku)

---

## 📸 Screenshots

<img width="1914" height="587" alt="image" src="https://github.com/user-attachments/assets/e26b2736-361a-42b1-8142-d02d4c760bda" />

<img width="1878" height="856" alt="image" src="https://github.com/user-attachments/assets/7e3e143d-7e4d-4526-9f0e-51a76dd777a9" />

<img width="1885" height="570" alt="image" src="https://github.com/user-attachments/assets/b971c766-e414-488c-8eb4-c83bfd87a6ec" />

<img width="1887" height="540" alt="image" src="https://github.com/user-attachments/assets/1715d579-a4ff-474e-9bec-29a4b3253a73" />

 👤 Author

**Reshma A**
