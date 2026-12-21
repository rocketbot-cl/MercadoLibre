



# MercadoLibre
  
Módulo para interagir com o Mercado Livre a partir do Rocketbot.  

*Read this in other languages: [English](Manual_MercadoLibre.md), [Português](Manual_MercadoLibre.pr.md), [Español](Manual_MercadoLibre.es.md)*
  
![banner](imgs/Banner_MercadoLibre.png)
## Como instalar este módulo
  
Para instalar o módulo no Rocketbot Studio, pode ser feito de duas formas:
1. Manual: __Baixe__ o arquivo .zip e descompacte-o na pasta módulos. O nome da pasta deve ser o mesmo do módulo e dentro dela devem ter os seguintes arquivos e pastas: \__init__.py, package.json, docs, example e libs. Se você tiver o aplicativo aberto, atualize seu navegador para poder usar o novo módulo.
2. Automático: Ao entrar no Rocketbot Studio na margem direita você encontrará a seção **Addons**, selecione **Install Mods**, procure o módulo desejado e aperte instalar.  


## Descrição do comando

### estabelecer credenciais
  
Define as credenciais para ter a API disponível
|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|client_id|client_id do Mercado Livre|Your client_id|
|client_secret|client_secret do Mercado Livre|Your client_secret|
|redirect_uri|redirect_uri do Mercado Livre|htpps://mercadolibre.cl/|
|code|code do Mercado Livre|TG-9999999999999999999999|
|Timeout opcional (segundos)|Tempo máximo de espera para a leitura da resposta do Mercado Livre, em segundos. Padrão 60 segundos.|60|

### 
  

|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|client_id|client_id of the app|Your client_id|
|redirect_uri|redirect_uri of the app|htpps://mercadolibre.cl/|

### 
  

|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|Filter|Order filter|Filter|
|Result|Variable where the result will be saved|result|

### 
  

|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|PACK_ID|Value of PACK_ID of the order|PACK_ID or ORDER_ID|
|Invoice path|Invoice path to upload|Path|

### 
  

|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|shipping_id|shipping_id of the shipping|shipping_id|
|Result|Variable where the result will be saved|Variable|

### 
  

|Parâmetros|Descrição|exemplo|
| --- | --- | --- |
|order_id|order_id of the billing|order_id|
|Result|Variable where the result will be saved|Variable|
