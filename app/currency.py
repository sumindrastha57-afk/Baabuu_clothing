import everapi

# akhu badu band  karvu padse ..
class Client(everapi.Client):
    def __init__(self, api_key, base=None):
        if base is None:
            base = f'https://api.freecurrencyapi.com/v1/latest?apikey={api_key}'
        super(Client, self).__init__(base, api_key)

    def status(self):
        return self._request('/status')

    def currencies(self, currencies=[]):
        if type(currencies) is not list:
            raise Exception("Currencies needs to be a list")

        return self._request('/currencies', params={
            'currencies': self._list_to_comma_seperated(currencies)
        })

    def latest(self, base_currency=None, currencies=[]):
        if type(currencies) is not list:
            raise Exception("Currencies needs to be a list")

        return self._request('/latest', params={
            'base_currency': base_currency,
            'currencies': self._list_to_comma_seperated(currencies)
        })

    def historical(self, date, base_currency=None, currencies=[]):
        if type(currencies) is not list:
            raise Exception("Currencies needs to be a list")

        return self._request('/historical', params={
            'date': date,
            'base_currency': base_currency,
            'currencies': self._list_to_comma_seperated(currencies)
        })

    def _list_to_comma_seperated(self, lst):
        return ','.join(lst)

class INRToEURConverter:
    def __init__(self, api_key):
        # Instantiate the client with the provided API key
        self.client = Client(api_key)

    def convert_inr_to_eur(self, amount_inr):
        try:
            # Get the latest exchange rates for INR to EUR
            response = self.client.latest(base_currency='INR', currencies=['EUR'])
            
            # Print the entire response for inspection
            # print(respsonse)

            # Extract the exchange rate from the response
            # Modify this part based on the actual structure of the response
            if not response:
                print("Error: Unable to retrieve exchange rate. Empty response.")
                return None
                
            data = response.get('data', {})
            exchange_rate = data.get('EUR')
            # Check if exchange_rate is None or not before proceeding
            if exchange_rate is None:
                print("Error: Unable to retrieve exchange rate.")
                return None

            # Convert the amount from INR to EUR
            amount_eur = amount_inr * exchange_rate
            return amount_eur
        except Exception as e:
            print(f"Error: Unable to retrieve exchange rate. Exception: {e}")
            return None
