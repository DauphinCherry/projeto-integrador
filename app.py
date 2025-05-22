from flask import Flask, render_template, request, url_for, flash, redirect
from werkzeug.exceptions import abort
from models import db, Fornecedor, Produto, Compra, CompraProduto
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your secret key'

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/login')
def login():
    return render_template('login.html')


@app.route('/list/produto', methods=('GET',))
def list_produto():
    produtos = Produto.query.all()
    return render_template("list_produto.html", produtos=produtos)


@app.route('/produto', methods=('GET', 'POST'))
def new_produto():
    if request.method == 'POST':
        nome = request.form['nome']
        marca = request.form['marca']

        produto = Produto(nome=nome, marca=marca)

        db.session.add(produto)
        db.session.commit()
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


@app.route('/list/fornecedor', methods=('GET',))
def list_fornecedor():
    fornecedores = Fornecedor.query.all()
    return render_template("list_fornecedor.html", fornecedores=fornecedores)


@app.route('/fornecedor', methods=('GET', 'POST'))
def new_fornecedor():
    if request.method == 'POST':
        nome = request.form['nome']
        endereco = request.form['endereco']

        fornecedor = Fornecedor(nome=nome, endereco=endereco)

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


@app.route('/compra', methods=['GET','POST'])
def cadastro_compra():
    fornecedores = Fornecedor.query.all()
    produtos = Produto.query.all()

    if request.method == 'POST':
        fornecedor_id = request.form['fornecedor']
        data_compra = datetime.now()
        nova_compra = Compra(fornecedor_id=fornecedor_id, data=data_compra)
        db.session.add(nova_compra)
        db.session.commit()

        produtos_ids = request.form.getlist('produto_id')
        quantidades = request.form.getlist('quantidade')
        precos_unitarios = request.form.getlist('preco_unitario')

        for produto_id, quantidade, preco_unitario in zip(produtos_ids, quantidades, precos_unitarios):
            item_compra = CompraProduto(
                compra_id=nova_compra.id,
                produto_id=int(produto_id),
                quantidade=int(quantidade),
                preco_unitario=float(preco_unitario)
            )
            db.session.add(item_compra)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('cadastro_compra.html', fornecedores=fornecedores, produtos=produtos)