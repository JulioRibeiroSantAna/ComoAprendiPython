from fastapi import FastAPI, Query
import requests

app = FastAPI()

@app.get("/api/hello")
def hello_world():
    """
    Endpoint de exemplo para testar a API. Retorna uma mensagem simples.
    """
    return {"message": "Hello, World!"}

@app.get("/api/restaurantes")
def get_restaurantes(restaurante: str = Query(None)):
    """"
    Endpoint para ver o cardápio dos restaurantes.
    """
    url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'
    response = requests.get(url)

    if response.status_code == 200:
        dados_json = response.json()
        if restaurante is None:
            return {'Dados': dados_json}
        
        dados_restaurante = []
        for item in dados_json:
            if item['Company'] == restaurante:
                dados_restaurante.append({
                    "item": item['Item'],
                    "price": item['price'],
                    "description": item['description']
                })
        return {'Restaurante:':restaurante, 'Cardápio': dados_restaurante}

    else:
        return {'error': f'Erro ao acessar a API. Código de status: {response.status_code} - {response.text}'}
