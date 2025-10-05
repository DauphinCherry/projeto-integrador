DROP TABLE IF EXISTS usuario;

CREATE TABLE usuario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome varchar(100) not null
);

DROP TABLE IF EXISTS instituicao;

CREATE TABLE instituicao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome varchar(100) not null,
    endereco varchar(100) null
);

DROP TABLE IF EXISTS fornecedor;

CREATE TABLE fornecedor (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome varchar(100) not null,
    endereco varchar(100) null
);

DROP TABLE IF EXISTS residente;

CREATE TABLE residente (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome varchar(100) not null,
    idade INTEGER not null,
    contato_emergencia varchar(100) not null
);

DROP TABLE IF EXISTS produto;

CREATE TABLE produto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome varchar(100) not null,
    preco decimal(10,2) null,
    quantidade integer null,
    marca varchar(100) null,
    categoria INTEGER not null default 6
);

DROP TABLE IF EXISTS compra;

CREATE TABLE compra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fornecedor_id INTEGER NOT NULL,
    data DATETIME NOT NULL,
    FOREIGN KEY (fornecedor_id) REFERENCES fornecedor (id)
);

DROP TABLE IF EXISTS compra_produto;

CREATE TABLE compra_produto (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    compra_id INTEGER NOT NULL,
    produto_id INTEGER NOT NULL,
    quantidade INTEGER NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    data_validade DATE,
    residente_id INTEGER,
    FOREIGN KEY (compra_id) REFERENCES compra (id),
    FOREIGN KEY (produto_id) REFERENCES produto (id),
    FOREIGN KEY (residente_id) REFERENCES residente (id)
);
