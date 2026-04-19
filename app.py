from flask import Flask, render_template, jsonify, request, redirect
import pandas as pd
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = "uploads"

# Load initial dataset
df = pd.read_csv("sentimentdataset.csv")
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]
df["Sentiment"] = df["Sentiment"].astype(str).str.strip().str.lower()

# Required dataset columns
REQUIRED_COLUMNS = ["Text", "Sentiment", "Likes", "Retweets", "Hour", "User"]

def load_new_dataset(path):
    global df
    data = pd.read_csv(path)
    data = data.loc[:, ~data.columns.str.contains("^Unnamed")]

    missing = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing:
        raise ValueError(f"Dataset missing required columns: {', '.join(missing)}")

    data["Sentiment"] = data["Sentiment"].astype(str).str.strip().str.lower()
    df = data


# ================= HOME + UPLOAD =================
@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        file = request.files.get("dataset")
        if file and file.filename.endswith(".csv"):
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], "uploaded.csv")
            file.save(save_path)
            try:
                load_new_dataset(save_path)
                message = "✅ Dataset uploaded & dashboard updated!"
            except Exception as e:
                message = f"❌ Error: {str(e)}"
        else:
            message = "❌ Please upload a valid .csv file."
    return render_template("index.html", message=message)


# ================= PAGE ROUTES (FRONTEND) =================
@app.route("/overview")
def overview():
    return render_template("overview.html")

@app.route("/wordclouds")
def wordclouds():
    return render_template("wordclouds.html")

@app.route("/sentiment")
def sentiment():
    return render_template("sentiment.html")

@app.route("/hourly")
def hourly():
    return render_template("hourly.html")

@app.route("/words")
def words():
    return render_template("words.html")

@app.route("/worldmap")
def worldmap():
    return render_template("worldmap.html")

@app.route("/engagement")
def engagement():
    return render_template("engagement.html")

  

# ================= API ROUTES (DATA FOR CHARTS) =================

@app.route("/sentiment-count")
def sentiment_count():
    return jsonify(df["Sentiment"].value_counts().to_dict())

@app.route("/hourly-sentiment")
def hourly_sentiment():
    hourly = df.groupby(["Hour","Sentiment"]).size().reset_index(name="Count")
    pivot = hourly.pivot(index="Hour", columns="Sentiment", values="Count").fillna(0)
    return jsonify(pivot.to_dict())

@app.route("/country-sentiment")
def country_sentiment():
    df = get_df()
    if df.empty or "Country" not in df.columns:
        return jsonify({})
    
    # Count sentiment per country
    grouped = df.groupby(["Country", "Sentiment"]).size().reset_index(name="Count")
    pivot = grouped.pivot(index="Country", columns="Sentiment", values="Count").fillna(0)
    
    # Convert to JSON-friendly dict
    data = pivot.to_dict(orient="index")
    return jsonify(data)

@app.route("/top-words/<sentiment>")
def top_words(sentiment):
    text = " ".join(df[df["Sentiment"] == sentiment]["Text"].astype(str)).lower().split()
    freq = {}
    for w in text:
        if len(w) > 4:
            freq[w] = freq.get(w,0)+1
    return jsonify(dict(sorted(freq.items(), key=lambda x: x[1], reverse=True)[:15]))

@app.route("/bubble-data")
def bubble_data():
    bubble = df.groupby("User")["Likes"].sum().reset_index().sort_values("Likes", ascending=False).head(30)
    return jsonify({"users":bubble["User"].tolist(),"likes":bubble["Likes"].tolist()})





# ================= START SERVER =================
if __name__ == "__main__":
    app.run(debug=True)
