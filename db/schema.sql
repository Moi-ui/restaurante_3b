CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'user', 
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT now()
);


CREATE TABLE IF NOT EXISTS produtos (
    id SERIAL PRIMARY KEY,
    codigo VARCHAR(64) UNIQUE,
    nome VARCHAR(255) NOT NULL,
    descricao TEXT,
    quantidade NUMERIC(12,3) DEFAULT 0 NOT NULL,
    unidade VARCHAR(10), 
    preco NUMERIC(12,2) DEFAULT 0,
    quantidade_minima NUMERIC(12,3) DEFAULT 0,
    quantidade_maxima NUMERIC(12,3),
    categoria VARCHAR(100),
    local_armazenamento VARCHAR(100),
    temperatura NUMERIC(6,2),
    data_fabricacao DATE,
    data_validade DATE,
    prazo_minimo INTEGER,
    fornecedor VARCHAR(255),
    lote VARCHAR(100),
    observacoes TEXT,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS movimentacao_estoque (
    id SERIAL PRIMARY KEY,
    produto_id INTEGER NOT NULL REFERENCES produtos(id) ON DELETE CASCADE,
    tipo_movimentacao VARCHAR(20) NOT NULL,
    quantidade NUMERIC(12,3) NOT NULL,
    usuario_id INTEGER REFERENCES usuarios(id) ON DELETE SET NULL,
    motivo VARCHAR(255),
    observacao TEXT,
    lote VARCHAR(100),
    data_movimentacao TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS backups (
    id SERIAL PRIMARY KEY,
    arquivo VARCHAR(500) NOT NULL,
    criado_em TIMESTAMP WITH TIME ZONE DEFAULT now()
);