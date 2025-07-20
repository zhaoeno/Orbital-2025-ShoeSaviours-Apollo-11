from flask import render_template
from datetime import datetime, time, timedelta, date as date_class
import pytz
import urllib.parse
import os
import joblib
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def apology(message, code=400):
    #Apologise to users
    def escape(s):
        #Escape special character
        for old, new in [
            ("-", "--"),
            ("_", "__"),
            ("?", "~q"),
            ("%", "~p"),
            ("#", "~h"),
            ("/", "~s"),
            ('"', "''"),
        ]:
            s = s.replace(old, new)
        return s

    return render_template("apology.html", top=code, bottom=escape(message)), code


ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS



SG_Time = pytz.timezone("Asia/Singapore")
#Time slot generating 

def generate_time_slots(open_time, close_time, slot_duration_minutes=60):
    slots = []
    today = date_class.today()
    current = datetime.combine(today, open_time, tzinfo=SG_Time)
    end = datetime.combine(today, close_time, tzinfo=SG_Time)

    while current + timedelta(minutes=slot_duration_minutes) <= end:
        start = current.time()
        end_slot = (current + timedelta(minutes=slot_duration_minutes)).time()
        slots.append((start, end_slot))
        current += timedelta(minutes=slot_duration_minutes)
    return slots


#Make Google calendar link to ask user to add it to calendar themselves 
def generate_googlecal_link(booking_date, booking_time, vendor_name, vendor_email, vendor_address, service_name, duration_minutes=60):
    base_url = "https://calendar.google.com/calendar/render?"
    
    # Singapore timezone to match with front end
    sg_tz = pytz.timezone("Asia/Singapore")

    # Create timezone-aware datetimes
    local_start = sg_tz.localize(datetime.combine(booking_date, booking_time))
    local_end = local_start + timedelta(minutes=duration_minutes)

    # Convert to UTC
    utc_start = local_start.astimezone(pytz.utc)
    utc_end = local_end.astimezone(pytz.utc)

    # Format as Google Calendar parameters
    params = {
        'action': 'TEMPLATE',
        'text': f"{service_name} with {vendor_name}",
        'dates': f"{utc_start.strftime('%Y%m%dT%H%M00Z')}/{utc_end.strftime('%Y%m%dT%H%M00Z')}",
        'details': f"Your service booking via shoeSaviours",
        'location': vendor_address,
        'add':vendor_email
    }

    return base_url + urllib.parse.urlencode(params)

#Handling the ML 
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
model_path = os.path.join(BASE_DIR, "project", "machinelearning", "hate_speech_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "project", "machinelearning", "hate_speech_vectorizer.pkl")

model = joblib.load(model_path)
vectorizer = joblib.load(vectorizer_path)

#Initialiise the sentiment analyser
analyzer = SentimentIntensityAnalyzer()

def is_hate_speech(text, threshold=0.7):
    sentiment_score = analyzer.polarity_scores(text)["compound"]
    vector = vectorizer.transform([text])
    
    # Get probability of hate speech class (Hate speech is 1)
    proba = model.predict_proba(vector)[0][1]  
    
    # Also get predicted class
    prediction = 1 if proba >= threshold else 0

    #To do debugging
    #print(f"Text: {text}, Prediction: {prediction}, Probability: {proba:.3f}, Sentiment: {sentiment_score}")

    if prediction == 1:
        #If it is happy but somehow flagged as hate, it is not considered as hate
        if sentiment_score >= 0.4:
            return False
        return True

    #If person has intend to hurt with negative words, consider as hate even if its not considerd as hate
    if sentiment_score <= -0.4:
        return True

    #If its really really not hate anymore
    return False
