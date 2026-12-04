# Product Review Sentiment Analysis

A small Flask application that asks you to sign in, then classifies product reviews as **positive**, **negative**, or **neutral**. It uses a TF-IDF text representation and a logistic regression classifier trained from the included CSV dataset. The model trains locally when the application starts; no API key or external service is needed.

## Demo login

- Username: `demo`
- Password: `review123`

This is a fixed demo account for learning and presentation. It is not a user-registration system and should not be used to protect a public production website.

## Requirements

- Python 3.10 or later
- pip

## Run on Windows

Open PowerShell in this project folder and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser and sign in with the demo login above. To stop the server, press `Ctrl+C` in PowerShell. If PowerShell blocks virtual-environment activation, run `.venv\Scripts\python.exe -m pip install -r requirements.txt` and `.venv\Scripts\python.exe app.py` instead.

## What the project does

1. The CSV file contains example reviews already labeled positive, negative, or neutral.
2. At startup, the model learns word patterns from those labeled examples.
3. After sign-in, you enter a review and press **Analyze review**.
4. The model estimates a sentiment label and confidence score, and the page displays the result.

TF-IDF converts review words into weighted numeric features. Logistic regression uses those features to choose one of the three labels. This is a small educational machine-learning example, not a deep-learning model; results depend on the size and quality of the example data.

## Project layout

```text
app.py                    Flask routes and input validation
sentiment_model.py        TF-IDF and logistic regression model
train_model.py            Standalone model training check
data/product_reviews.csv  Labeled example reviews
templates/login.html      Demo sign-in page
templates/index.html      Review form and result view
static/style.css          Responsive interface styles
tests/test_app.py         Route and input validation tests
```

## Train and test

The model trains from `data/product_reviews.csv` each time the app starts. Add labeled rows with `review` and `sentiment` columns to extend the sample data. Sentiment labels must be `positive`, `negative`, or `neutral`.

```powershell
python train_model.py
python -m unittest discover -s tests -v
```

## JSON endpoint

`POST /analyze` also accepts JSON and returns a sentiment and confidence score:

```json
{"review": "Excellent quality and fast delivery."}
```

```json
{"sentiment": "positive", "confidence": 48.6}
```

Confidence is the model's probability for its selected class, not a guarantee of correctness. The bundled dataset is intentionally small for a classroom demo and should not be treated as a production-quality model.