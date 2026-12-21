



# MercadoLibre
  
Module for interacting with MercadoLibre from Rocketbot.  

*Read this in other languages: [English](Manual_MercadoLibre.md), [Português](Manual_MercadoLibre.pr.md), [Español](Manual_MercadoLibre.es.md)*
  
![banner](imgs/Banner_MercadoLibre.png)
## How to install this module
  
To install the module in Rocketbot Studio, it can be done in two ways:
1. Manual: __Download__ the .zip file and unzip it in the modules folder. The folder name must be the same as the module and inside it must have the following files and folders: \__init__.py, package.json, docs, example and libs. If you have the application open, refresh your browser to be able to use the new module.
2. Automatic: When entering Rocketbot Studio on the right margin you will find the **Addons** section, select **Install Mods**, search for the desired module and press install.  


## Description of the commands

### Set credentials
  
Set credentials to make available the API
|Parameters|Description|example|
| --- | --- | --- |
|client_id|client_id of MercadoLibre|Your client_id|
|client_secret|client_secret of MercadoLibre|Your client_secret|
|redirect_uri|redirect_uri of MercadoLibre|htpps://mercadolibre.cl/|
|code|code of MercadoLibre|TG-9999999999999999999999|
|Optional timeout (seconds)|Maximum wait time for reading the response from Mercado Libre, in seconds. Default 60 seconds.|60|

### Get code
  
Get the code to work with the API
|Parameters|Description|example|
| --- | --- | --- |
|client_id|client_id of the app|Your client_id|
|redirect_uri|redirect_uri of the app|htpps://mercadolibre.cl/|

### Get all orders
  
Get all the orders from the seller
|Parameters|Description|example|
| --- | --- | --- |
|Filter|Order filter|Filter|
|Result|Variable where the result will be saved|result|

### Upload invoice
  
Upload invoice
|Parameters|Description|example|
| --- | --- | --- |
|PACK_ID|Value of PACK_ID of the order|PACK_ID or ORDER_ID|
|Invoice path|Invoice path to upload|Path|

### Get shipping details
  
Get shipping details
|Parameters|Description|example|
| --- | --- | --- |
|shipping_id|shipping_id of the shipping|shipping_id|
|Result|Variable where the result will be saved|Variable|

### Get billing info
  
Get the information uploaded in an order regarding a buyer's billing data
|Parameters|Description|example|
| --- | --- | --- |
|order_id|order_id of the billing|order_id|
|Result|Variable where the result will be saved|Variable|
