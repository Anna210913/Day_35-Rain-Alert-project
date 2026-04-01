from dotenv import load_dotenv
import os
load_dotenv()

import requests
from twilio.rest import Client

MY_LAT =0.315688
MY_LONG=32.578114

OWM_Endpoint ="https://api.openweathermap.org/data/2.5/forecast"
api_key = os.getenv("OPENWEATHER_API_KEY")

account_sid =os.getenv("TWILIO_ACCOUNT_SID")
auth_token =os.getenv("TWILIO_AUTH_TOKEN")


weather_params ={
    "lat":-0.368229,
    "lon":35.285442,
    "appid":api_key,
    "cnt": 4,
}


response = requests.get(OWM_Endpoint, params=weather_params)
response.raise_for_status()
weather_data=response.json()
#print(weather_data["list"][0]["weather"][0]["id])

will_rain =False
for hour_data in weather_data["list"]:
    condition_code =hour_data["weather"][0]["id"]
    if int(condition_code)<700:
        will_rain =True
if will_rain:
    client =Client(account_sid, auth_token)
    message =client.messages \
        .create(
        body= "Bring an umbrella, today it shall rain.",
        from_= os.getenv("TWILIO_PHONE_NUMBER"),
        to =os.getenv("MY_PHONE_NUMBER"),
    )

    print(message.status)


