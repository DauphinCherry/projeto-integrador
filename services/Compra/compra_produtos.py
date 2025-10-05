from sqlalchemy import and_
from datetime import datetime
from app import db  # ajuste conforme a sua estrutura
from models import Compra, CompraProduto, Produto  # ajuste conforme necessário
from flask import render_template, request, flash

def compra_produtos(fornecedor, produtos, quantd, precos_unit, datas_validade=None, residentes_ids=None):
    for i, (produto_id, quantidade, preco_unitario) in enumerate(zip(produtos, quantd, precos_unit)):
        # Se não existir, cria nova compra e item
        nova_compra = Compra(fornecedor_id=fornecedor, data=datetime.now())
        db.session.add(nova_compra)
        db.session.commit()

        data_validade = None
        if datas_validade and datas_validade[i]:
            data_validade = datetime.strptime(datas_validade[i], '%Y-%m-%d').date()

        residente_id = None
        if residentes_ids and residentes_ids[i]:
            residente_id = residentes_ids[i]

        novo_item = CompraProduto(
            compra_id=nova_compra.id,
            produto_id=int(produto_id),
            quantidade=int(quantidade),
            preco_unitario=float(preco_unitario),
            data_validade=data_validade,
            residente_id=residente_id
        )

        db.session.add(novo_item)

    db.session.commit()

def compra_existe(compra_id, produto_id):
    return db.session.query(CompraProduto).filter_by(
        compra_id=compra_id,
        produto_id=produto_id
    ).first()

