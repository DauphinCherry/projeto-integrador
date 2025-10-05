from flask import Flask, render_template, request, url_for, flash, redirect
from models import db, Fornecedor, Produto, CompraProduto, Residente
from services.Produto.produto_services import *
from services.Fornecedor.fornecedor_services import *
from services.Compra.compra_produtos import *
from services.dashboard_services import *
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your secret key'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
migrate = Migrate(app, db)

@app.route('/', methods=['GET', 'POST'])
def index():
    # Sempre filtra por quantidade > 0
    query = CompraProduto.query.join(CompraProduto.produto).filter(CompraProduto.quantidade > 0)

    if request.method == 'POST':
        nome = request.form.get('nome', '').strip()
        marca = request.form.get('marca', '').strip()
        categoria = request.form.get('categoria', '').strip()

        if nome:
            query = query.filter(Produto.nome.ilike(f'%{nome}%'))
        if marca:
            query = query.filter(Produto.marca.ilike(f'%{marca}%'))
        if categoria:
            query = query.filter(Produto.categoria == categoria)

    compras = query.all()
    return render_template("index.html", compras=compras)

@app.route('/<int:id>/delete', methods=('POST',))
def del_inventario(id):
    compra = CompraProduto.query.get(id)

    db.session.delete(compra)
    db.session.commit()

    flash('Removido com sucesso!',"success")
    return redirect(url_for('index'))

@app.route('/<int:id>/compra', methods=('GET', 'POST'))
def edit_compra(id):
    compra = CompraProduto.query.get(id)

    if not compra:
        flash("Compra não encontrada!", "danger")
        return redirect(url_for('index'))
    else:
        if request.method == 'POST':
            compra.quantidade = request.form['Nova quantidade']
            if int (compra.quantidade) <= 0 :  
                flash("Quantidade deve ser maior que zero!", "danger")
                return render_template('edit_inventario.html', compra=compra)

            db.session.add(compra)
            db.session.commit()

            flash('Quantidade alterada com sucesso!','success')
            return redirect(url_for('index'))
        return render_template('edit_inventario.html', compra=compra)


@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/list/produto', methods=('GET', 'POST'))
def list_produto():
    if request.method == 'GET':
        produtos = Produto.query.all()
        return render_template("list_produto.html", produtos=produtos)
    else:
        nome = request.form['produto']
        if not nome:
            flash("Informe pelo menos um critério de pesquisa!", "danger")
            return redirect(url_for('list_produto'))

        produtos = filtrar_produto(nome)
        
        if not produtos:
            flash("Nenhum produto encontrado com os critérios informados.", "warning")

        return render_template("list_produto.html", produtos=produtos)


@app.route('/produto', methods=('GET', 'POST'))
def new_produto():
    if request.method == 'POST':
        nome = request.form['nome']
        marca = request.form['marca']
        categoria = request.form['produto_id']

        produto = Produto(nome=nome, marca=marca, categoria=categoria)

        if produto_existe(nome, marca):
            flash("Produto já cadastrado!", "danger")
            return redirect(url_for('list_produto'))

        db.session.add(produto)
        db.session.commit()
        flash("Produto adicionado com sucesso!", "success")
        return redirect(url_for('list_produto'))
        
    return render_template('new_produto.html')


@app.route('/<int:id>/produto', methods=('GET', 'POST'))
def edit_produto(id):
    produto = Produto.query.get(id)

    if not produto:
        flash("Produto não encontrado!", "danger")
        return redirect(url_for('index'))
    else:
        if request.method == 'POST':
            produto.nome = request.form['nome']
            produto.marca = request.form['marca']

            db.session.add(produto)
            db.session.commit()

            flash('Produto alterado com sucesso!','success')
            return redirect(url_for('list_produto'))

    return render_template('edit_produto.html', produto=produto)


@app.route('/<int:id>/delete', methods=('POST',))
def del_produto(id):
    produto = Produto.query.get(id)

    db.session.delete(produto)
    db.session.commit()

    flash('"{}" foi removido com sucesso!'.format(produto.nome),"success")
    return redirect(url_for('list_produto'))


@app.route('/list/fornecedor', methods=('GET', 'POST'))
def list_fornecedor():
    if request.method == 'GET': 
        fornecedores = Fornecedor.query.all()       
        return render_template("list_fornecedor.html", fornecedores=fornecedores)
    else:
        nome = request.form['fornecedor']
        if not nome:
            flash("Informe pelo menos um critério de pesquisa!", "danger")
            return redirect(url_for('list_fornecedor'))

        fornecedores = filtrar_fornecedor(nome)
        
        if not fornecedores:
            flash("Nenhum produto encontrado com os critérios informados.", "warning")

        return render_template("list_fornecedor.html", fornecedores=fornecedores)


@app.route('/fornecedor', methods=('GET', 'POST'))
def new_fornecedor():
    if request.method == 'POST':
        nome = request.form['nome']
        endereco = request.form['endereco']

        fornecedor = Fornecedor(nome=nome, endereco=endereco)

        if fornecedor_existe(nome, endereco):
            flash("Fornecedor já cadastrado!", "danger")
            return redirect(url_for('list_fornecedor'))

        db.session.add(fornecedor)
        db.session.commit()
        return redirect(url_for('list_fornecedor'))

    return render_template('new_fornecedor.html')


@app.route('/<int:id>/fornecedor', methods=('GET', 'POST', 'DELETE'))
def edit_fornecedor(id):
    fornecedor = Fornecedor.query.get(id)

    if not fornecedor:
        flash("Fornecedor não encontrado!", "danger")
        return redirect(url_for('index'))
    else:
        print(request.method)
        if request.method == 'POST':
            fornecedor.nome = request.form['nome']
            fornecedor.endereco = request.form['endereco']

            db.session.add(fornecedor)
            db.session.commit()

            flash('Fornecedor alterado com sucesso!','success')
            return redirect(url_for('list_fornecedor'))

    return render_template('edit_fornecedor.html', fornecedor=fornecedor)


@app.route('/<int:id>/fornecedor/delete', methods=('POST',))
def del_fornecedor(id):
    fornecedor = Fornecedor.query.get(id)

    db.session.delete(fornecedor)
    db.session.commit()

    flash('"{}" foi removido com sucesso!'.format(fornecedor.nome), "success")
    return redirect(url_for('list_fornecedor'))


@app.route('/baixa-estoque', methods=['GET', 'POST'])
def baixa_estoque():
    if request.method == 'POST':
        produtos_ids = request.form.getlist('produto_id[]')
        quantidades = request.form.getlist('quantidade[]')

        try:
            for produto_id, quantidade in zip(produtos_ids, quantidades):
                if not produto_id or not quantidade:
                    continue
                
                compra = CompraProduto.query.filter_by(produto_id=produto_id).first()
                if not compra:
                    flash(f"Produto não encontrado no estoque!", "danger")
                    continue

                nova_quantidade = compra.quantidade - int(quantidade)
                if nova_quantidade < 0:
                    flash(f"Quantidade insuficiente para o produto {compra.produto.nome}!", "danger")
                    continue

                if nova_quantidade == 0:
                    # Se a quantidade chegar a zero, remove o item do estoque
                    db.session.delete(compra)
                    flash(f"Produto {compra.produto.nome} foi totalmente consumido e removido do estoque.", "warning")
                else:
                    # Se ainda houver quantidade, atualiza
                    compra.quantidade = nova_quantidade
                    db.session.add(compra)

            db.session.commit()
            flash("Baixa no estoque realizada com sucesso!", "success")
            return redirect(url_for('index'))

        except Exception as e:
            db.session.rollback()
            flash("Erro ao realizar baixa no estoque. Por favor, tente novamente.", "danger")
            return redirect(url_for('baixa_estoque'))

    # GET request
    compras = CompraProduto.query.join(CompraProduto.produto).all()
    return render_template('baixa_estoque.html', compras=compras)

@app.route('/compra', methods=['GET','POST'])
def cadastro_compra():
    fornecedores = Fornecedor.query.all()
    produtos = Produto.query.all()
    residentes = Residente.query.all()
    
    if request.method == 'POST':
        fornecedor_id = request.form['fornecedor']
        produtos_ids = request.form.getlist('produto_id')
        quantidades = request.form.getlist('quantidade')
        precos_unitarios = request.form.getlist('preco_unitario')
        datas_validade = request.form.getlist('data_validade')
        residentes_ids = request.form.getlist('residente_id')

        for quantidade, preco_unitario in zip(quantidades, precos_unitarios):
            if int(quantidade) <= 0 or float(preco_unitario) <= 0:
                flash("Quantidade e preço unitário devem ser maiores que zero!", "danger")
                return render_template('cadastro_compra.html', fornecedores=fornecedores, produtos=produtos, residentes=residentes)

        for i, produto_id in enumerate(produtos_ids):
            produto = Produto.query.get(produto_id)
            if produto.categoria == 5:  # 5 = Medicamento
                if not datas_validade[i]:
                    flash("Data de validade é obrigatória para medicamentos!", "danger")
                    return render_template('cadastro_compra.html', fornecedores=fornecedores, produtos=produtos, residentes=residentes)
                if not residentes_ids[i]:
                    flash("Residente é obrigatório para medicamentos!", "danger")
                    return render_template('cadastro_compra.html', fornecedores=fornecedores, produtos=produtos, residentes=residentes)

        compra_produtos(fornecedor_id, produtos_ids, quantidades, precos_unitarios, datas_validade, residentes_ids)
        
        return redirect(url_for('index'))

    return render_template('cadastro_compra.html', fornecedores=fornecedores, produtos=produtos, residentes=residentes)


from services.common.route_utils import list_entities, create_entity, edit_entity, delete_entity

@app.route('/list/residente', methods=['GET'])
def list_residente():
    return list_entities(
        model=Residente,
        template='list_residente.html'
    )

@app.route('/residente', methods=['GET', 'POST'])
def new_residente():
    return create_entity(
        model=Residente,
        form_fields=['nome', 'idade', 'contato_emergencia'],
        template='new_residente.html',
        success_url='list_residente',
        flash_messages={
            'success': 'Residente adicionado com sucesso!'
        }
    )

@app.route('/<int:id>/residente', methods=['GET', 'POST'])
def edit_residente(id):
    return edit_entity(
        model=Residente,
        id=id,
        form_fields=['nome', 'idade', 'contato_emergencia'],
        template='edit_residente.html',
        success_url='list_residente',
        flash_messages={
            'not_found': 'Residente não encontrado!',
            'success': 'Residente atualizado com sucesso!'
        }
    )

@app.route('/<int:id>/residente/delete', methods=['POST'])
def delete_residente(id):
    return delete_entity(
        model=Residente,
        id=id,
        success_url='list_residente',
        flash_messages={
            'success': 'Residente removido com sucesso!'
        }
    )

    return redirect(url_for('list_residente'))

if __name__ == '__main__':
    app.run(debug=True)