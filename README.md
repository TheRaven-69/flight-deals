# Flight Deals

Flight Deals is a Python automation project that helps track cheaper flight offers.

The app reads a list of destinations and target prices from a Sheety spreadsheet, searches for available flights through the Amadeus API, and sends a notification when it finds a flight cheaper than the saved price.

## What It Does

- Gets destination data from Sheety
- Finds missing IATA city codes
- Searches return flights from London (`LON`)
- Compares current flight prices with the target prices in the spreadsheet
- Sends alerts by SMS and email when a cheaper flight is found

## Project Structure

```text
flight-deals/
|-- main.py                  # Application entry point
|-- data_manager.py          # Works with Sheety data
|-- flight_search.py         # Searches flights with the Amadeus API
|-- flight_data.py           # Finds the cheapest flight result
|-- notification_manager.py  # Sends SMS, WhatsApp, and email alerts
|-- requirements.txt         # Python dependencies
`-- .env.example             # Environment variable template
```

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file:

```powershell
Copy-Item .env.example .env
```

4. Add your API keys and credentials to `.env`.

Required environment variables:

```env
AMADEUS_API_KEY=
AMADEUS_API_SECRET=
SHEETY_TOKEN_PRICES=
SHEETY_PRICES_ENDPOINT=
SHEETY_USERS_ENDPOINT=
EMAIL_PROVIDER_SMTP_ADDRESS=
MY_EMAIL=
MY_EMAIL_PASSWORD=
TWILIO_SID=
TWILIO_AUTH_TOKEN=
TWILIO_WHATSAPP_NUMBER=
TWILIO_VERIFIED_NUMBER=
```

## Run

```powershell
python main.py
```

By default, the app searches flights from `LON` for dates between tomorrow and six months from today.
