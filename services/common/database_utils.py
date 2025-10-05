from sqlalchemy import and_

def entity_exists(model, **fields):
    """
    Verifica se uma entidade existe com os campos especificados
    
    Args:
        model: O modelo SQLAlchemy para verificar
        **fields: Campos e valores para filtrar
        
    Returns:
        bool: True se a entidade existe, False caso contrário
    """
    filters = [getattr(model, field) == value for field, value in fields.items()]
    return model.query.filter(and_(*filters)).first() is not None

def filter_by_field(model, field_name, value):
    """
    Filtra entidades por um campo específico usando LIKE
    
    Args:
        model: O modelo SQLAlchemy para filtrar
        field_name: O nome do campo para filtrar
        value: O valor para procurar (será usado com LIKE %value%)
        
    Returns:
        list: Lista de entidades encontradas
    """
    return model.query.filter(
        getattr(model, field_name).like(f"%{value}%")
    ).all()