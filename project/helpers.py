from flask import render_template
from datetime import datetime, time, timedelta, date as date_class
import pytz
import urllib.parse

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
def generate_googlecal_link(booking_date, booking_time, vendor_name, service_name, duration_minutes=60):
    base_url = "https://calendar.google.com/calendar/render?"

    start_dt = datetime.combine(booking_date, booking_time)
    end_dt = start_dt + timedelta(minutes=duration_minutes)

    params = {
        'action': 'TEMPLATE',
        'text': f"{service_name} with {vendor_name}",
        'dates': f"{start_dt.strftime('%Y%m%dT%H%M00Z')}/{end_dt.strftime('%Y%m%dT%H%M00Z')}",
        'details': 'Your service booking via our site.',
        'location': vendor_name,
    }

    return base_url + urllib.parse.urlencode(params)