# Day_35-Rain-Alert-project
A Rain Alert project that checks the weather forecast and sends an SMS notification if rain is expected.

It uses the OpenWeather API to fetch weather data and the Twilio API to send SMS alerts

🔐 What is API Authentication (and why do we need it?)
API Authentication is the process of verifying your identity when making requests to an API. Think of it like logging into a service:
            The API needs to know who you are
            It uses an API key or token as your “password”
It prevents unauthorized access, Tracks usage (rate limits, billing) and Secures sensitive data

## How the project works:
- The program sends a request to the OpenWeather API with Latitude & longitude and API key for authentication
- The API returns weather forecast data (in JSON format)
- The program loops through upcoming hours and checks weather condition codes
- If any condition code indicates rain (< 700):
- A flag (will_rain) is set to True
- If rain is expected, The Twilio API is used to send an SMS
- The message alerts the user to bring an umbrella ☔

## ⚠️ Important Note (for anyone trying this project)
To run this project yourself, you will need to:
1. Create your own Twilio account
2. Use your own Twilio phone number (sender) and Personal phone number (receiver)
3. Generate your own API keys and Account SID and Auth Token


## What I learned:
- 🔐 API Authentication:
    Using API keys to access services
    Understanding why authentication is required
- Working with OpenWeather APIs🌦️
- Making requests with parameters
- Interpreting weather condition codes
- Sending SMS with Twilio API
- Setting up a Twilio client
- Sending real-world notifications
- Environment Variables
- Storing sensitive data securely
- Avoiding hardcoding API keys in source code
- Automation with GitHub Actions
- Scheduling scripts to run automatically
- Turning a Python script into a real-time alert system
- Combining multiple APIs into one workflow
- Building something genuinely useful
