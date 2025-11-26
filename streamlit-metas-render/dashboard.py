-- SQL Script to create tables and insert initial data
CREATE TABLE IF NOT EXISTS tabela_metas (
    id SERIAL PRIMARY KEY,
    colaborador VARCHAR(200) NOT NULL,
    meta NUMERIC(14,2) NOT NULL,
    realizado NUMERIC(14,2) NOT NULL,
    mes VARCHAR(50) NOT NULL,
    setor VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL,
    role VARCHAR(50) DEFAULT 'user'
);

-- Insert sample metas
INSERT INTO tabela_metas (colaborador, meta, realizado, mes, setor) VALUES
('Ana Costa', 50000, 55000, 'Janeiro', 'Comercial'),
('João Silva', 50000, 48000, 'Janeiro', 'Comercial'),
('Pedro Lima', 40000, 36000, 'Janeiro', 'Operações'),
('Marcos Andrade', 45000, 48000, 'Janeiro', 'Comercial'),
('Aline Torres', 42000, 44000, 'Janeiro', 'Comercial');
