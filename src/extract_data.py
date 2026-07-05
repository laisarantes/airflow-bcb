import logging
import requests

def extract(**kwargs):
    ds_nodash = kwargs["ds_nodash"]
    url = f"https://www.bcb.gov.br/api/servico/sitebcb/cotacoes/{ds_nodash}.csv"

    logging.info(f"Iniciando extração dos dados de {ds_nodash}.")

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        csv_data = response.text

        if not csv_data.strip():
            logging.warning("A API retornou um arquivo CSV vazio.")
            return None

        logging.info("Extração concluída com sucesso.")

        return csv_data

    except requests.exceptions.Timeout:
        logging.error("Tempo limite excedido ao acessar a API.")
        return None

    except requests.exceptions.HTTPError as e:
        logging.error(f"Erro HTTP: {e}")
        return None

    except requests.exceptions.RequestException as e:
        logging.error(f"Erro na requisição: {e}")
        return None 
    
    
    