from models import Fornecedor
from services.common.database_utils import entity_exists, filter_by_field

def fornecedor_existe(nome, endereco):
    return entity_exists(Fornecedor, nome=nome, endereco=endereco)

def filtrar_fornecedor(nome):
    return filter_by_field(Fornecedor, 'nome', nome)
