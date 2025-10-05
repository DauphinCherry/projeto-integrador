from models import Produto
from services.common.database_utils import entity_exists, filter_by_field

def produto_existe(nome, marca):
    return entity_exists(Produto, nome=nome, marca=marca)

def filtrar_produto(nome): 
    return filter_by_field(Produto, 'nome', nome)