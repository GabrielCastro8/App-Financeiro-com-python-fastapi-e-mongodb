from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

#banco
db = client['controle_financeiro']

#colecao
transacoes_collection = db["transacoes"]

