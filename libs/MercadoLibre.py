import meli
from meli.rest import ApiException
import json
import requests
from requests.structures import CaseInsensitiveDict
import os
import math
from pathlib import Path


DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta



def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to MercadoLibre within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"MercadoLibre did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with MercadoLibre: {e}")


class MercadoLibre:

    def __init__(self, client_secret, redirect_uri, client_id, code, access_token='', refresh_token='', timeout=None):
        self.CLIENT_SECRET = client_secret
        self.REDIRECT_URI = redirect_uri
        self.CLIENT_ID = client_id
        self.code = code
        self.configuration = meli.Configuration(
            host="https://api.mercadolibre.com"
        )
        self.access_token = access_token
        self.refresh_token = refresh_token
        self.user_id = None
        
        
        if timeout not in (None, ""):
            try:
                timeout = float(timeout)
            except ValueError:
                raise Exception("El timeout debe ser un número de segundos")
            if not math.isfinite(timeout) or timeout <= 0:
                raise Exception("El timeout debe ser mayor que 0")
        
    
        self.timeout=(timeout if timeout not in (None, "") else DEFAULT_CONNECT_TIMEOUT, DEFAULT_READ_TIMEOUT)
        
    def get_access_token(self, file_credentials,grant_type='authorization_code'):

        with meli.ApiClient() as client:
            api_instance = meli.OAuth20Api(client)
            client_id = self.CLIENT_ID  # Your client_id
            client_secret = self.CLIENT_SECRET  # Your client_secret
            redirect_uri = self.REDIRECT_URI  # Your redirect_uri
            code = self.code  # The parameter CODE
            refresh_token = self.refresh_token  # Your refresh_token
        try:
            # Request Access Token
            api_response = api_instance.get_token(grant_type=grant_type, client_id=client_id,
                                                  client_secret=client_secret, redirect_uri=redirect_uri, code=code,
                                                  refresh_token=refresh_token, _request_timeout=self.timeout)
            self.access_token = api_response["access_token"]
            self.refresh_token = api_response["refresh_token"]
            self.user_id = api_response["user_id"]
            self.write_credentials(api_response, file_credentials)
            print(api_response)
            return api_response
        except ApiException as exception:
            print(f"Exception when calling OAuth20Api->get_token: {exception}\n")

    def get_refresh_token(self):
        print()

    def write_credentials(self, credentials, file_credentials):
        with open(file_credentials, 'w') as outfile:
            json.dump(credentials, outfile)

    def get_resource(self, resource):
        # Enter a context with an instance of the API client
        if self.access_token is None:
            raise Exception("Access token has not been generated ")

        with meli.ApiClient() as api_client:
            # Create an instance of the API class
            api_instance = meli.RestClientApi(api_client)
            access_token = self.access_token  # Your access token.
        try:
            # Resource path GET
            api_response = api_instance.resource_get(resource, access_token, _request_timeout=self.timeout)
            results = api_response
            return results
        except ApiException as e:
            print("Exception when calling RestClientApi->resource_get: %s\n" % e)

    def upload_invoice(self, pack_id, path_file):
        url = "https://api.mercadolibre.com/packs/{pack_id}/fiscal_documents".format(pack_id=pack_id)
        headers = CaseInsensitiveDict()
        headers["Authorization"] = "Bearer {access_token}".format(access_token=self.access_token)
        files = {'fiscal_document': open(path_file, 'rb')}
        resp = request("post", url, timeout=self.timeout, files=files, headers=headers)
        print(resp.text)
    
    def get_billing_info(self, order_id):
        url = "https://api.mercadolibre.com/orders/{order_id}/billing_info".format(order_id=str(order_id))
        headers = CaseInsensitiveDict()
        headers["Authorization"] = "Bearer {access_token}".format(access_token=self.access_token)
        resp = request("get", url, timeout=self.timeout, headers=headers)
        
        resp_json = resp.text
        return resp_json


