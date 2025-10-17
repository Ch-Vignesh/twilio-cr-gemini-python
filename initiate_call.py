import os
from twilio.rest import Client

# Twilio credentials (use your real ones)
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_sid, auth_token)

# Your ngrok or deployed URL (same as NGROK_URL in .env)
ngrok_url = os.getenv("NGROK_INITIATE_URL")

# Replace this with your actual phone number
to_number = os.getenv("TO_NUMBER")  # E.g., "+1234567890"
from_number = os.getenv("FROM_NUMBER")  # Your Twilio number

call = client.calls.create(
    to=to_number,
    from_=from_number,
    url=f"{ngrok_url}/twiml"
)

print(f"Call initiated. SID: {call.sid}")
