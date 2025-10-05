from flask import render_template, request, flash, redirect, url_for
from models import db

def list_entities(model, template, search_field=None, search_function=None, flash_messages=None):
    """
    Função genérica para listar entidades com opção de busca
    """
    if flash_messages is None:
        flash_messages = {
            'no_search_criteria': "Informe pelo menos um critério de pesquisa!",
            'no_results': "Nenhum registro encontrado com os critérios informados."
        }

    if request.method == 'GET':
        entities = model.query.all()
        return render_template(template, **{model.__tablename__ + 's': entities})
    else:
        search_value = request.form.get(search_field, '').strip()
        if not search_value:
            flash(flash_messages['no_search_criteria'], "danger")
            return redirect(url_for(f'list_{model.__tablename__}'))

        if search_function:
            entities = search_function(search_value)
        else:
            entities = model.query.filter(getattr(model, search_field).like(f"%{search_value}%")).all()
        
        if not entities:
            flash(flash_messages['no_results'], "warning")

        return render_template(template, **{model.__tablename__ + 's': entities})

def create_entity(model, form_fields, template, success_url, exists_check=None, flash_messages=None):
    """
    Função genérica para criar entidades
    """
    if flash_messages is None:
        flash_messages = {
            'exists': "Registro já cadastrado!",
            'success': "Registro adicionado com sucesso!"
        }

    if request.method == 'POST':
        data = {field: request.form[field] for field in form_fields}
        
        if exists_check and exists_check(**data):
            flash(flash_messages['exists'], "danger")
            return redirect(url_for(success_url))

        entity = model(**data)
        db.session.add(entity)
        db.session.commit()
        
        flash(flash_messages['success'], "success")
        return redirect(url_for(success_url))

    return render_template(template)

def edit_entity(model, id, form_fields, template, success_url, flash_messages=None):
    """
    Função genérica para editar entidades
    """
    if flash_messages is None:
        flash_messages = {
            'not_found': "Registro não encontrado!",
            'success': "Registro atualizado com sucesso!"
        }

    entity = model.query.get(id)
    
    if not entity:
        flash(flash_messages['not_found'], "danger")
        return redirect(url_for(success_url))

    if request.method == 'POST':
        for field in form_fields:
            setattr(entity, field, request.form[field])

        db.session.add(entity)
        db.session.commit()
        
        flash(flash_messages['success'], "success")
        return redirect(url_for(success_url))

    return render_template(template, **{model.__tablename__: entity})

def delete_entity(model, id, success_url, flash_messages=None):
    """
    Função genérica para deletar entidades
    """
    if flash_messages is None:
        flash_messages = {
            'success': "Registro removido com sucesso!"
        }

    entity = model.query.get(id)
    if entity:
        db.session.delete(entity)
        db.session.commit()
        flash(flash_messages['success'], "success")

    return redirect(url_for(success_url))