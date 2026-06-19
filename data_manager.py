import requests
import os
from dotenv import load_dotenv
from logging import getLogger

logger = getLogger(__name__)

load_dotenv()

SHEETY_TOKEN = os.getenv("SHEETY_TOKEN_PRICES")
SHEETY_ENDPOINT = os.getenv("SHEETY_ENDPOINT_PRICES")

class DataManager:
    
    def __init__(self):
        self.brearer_headers =  {
            "Authorization": f"Bearer {SHEETY_TOKEN}"
                }
        self.prices_endpoint = os.environ["SHEETY_PRICES_ENDPOINT"]
        self.users_endpoint = os.environ["SHEETY_USERS_ENDPOINT"] 
        self.destination_data = {}
        self.customer_data = {}


    def get_destination_data(self):
        response = requests.get(url=self.prices_endpoint, headers=self.brearer_headers)
        data = response.json()
        self.destination_data = data["prices"]
        return self.destination_data

    def update_destination_codes(self):
        for city in self.destination_data:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }

            responce = requests.put(url=f"{os.environ["SHEETY_PRICES_ENDPOINT"]}/{city['id']}", json=new_data, headers=self.brearer_headers)
        print(responce.text)

    def get_customer_emails(self):
        response = requests.get(url=self.users_endpoint, headers=self.brearer_headers)
        data = response.json()
        self.customer_data = data["users"]
        return self.customer_data