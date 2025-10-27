CREATE DATABASE IF NOT EXISTS banco_talentos CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE banco_talentos;

CREATE TABLE IF NOT EXISTS candidatos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(200) NOT NULL,
  email VARCHAR(200),
  telefone VARCHAR(50),
  arquivo_cv VARCHAR(500), -- caminho no filesystem ou nome do arquivo se optar por storage local
  texto_cv LONGTEXT,       -- opcional: armazenar texto extraído do PDF para buscas mais rápidas
  habilidades TEXT,
  experiencia TEXT,
  criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS historico_buscas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  vaga VARCHAR(255) NOT NULL,
  requisitos TEXT,        
  data_busca DATETIME DEFAULT CURRENT_TIMESTAMP,
  resultados JSON,         
  usuario VARCHAR(100)     
);

INSERT INTO candidatos (nome, email, arquivo_cv, habilidades, experiencia)
VALUES
('João Silva', 'joao@example.com', 'uploads/cvs/joao_silva.pdf', 'Python, Flask, SQL', '3 anos em backend'),
('Maria Souza', 'maria@example.com', 'uploads/cvs/maria_souza.pdf', 'Python, HTML, CSS', '2 anos em fullstack'),
('Pedro Lima', 'pedro@example.com', 'uploads/cvs/pedro_lima.pdf', 'Java, SQL, Docker', '4 anos em backend'),
('Ana Beatriz Rocha', 'ana.rocha@example.com', 'uploads/cvs/ana_rocha.pdf', 'Python, Django, REST API, Inglês B2', '5 anos em desenvolvimento web'),
('Lucas Fernandes', 'lucas.fernandes@example.com', 'uploads/cvs/lucas_fernandes.pdf', 'C#, .NET, SQL Server', '6 anos em sistemas corporativos'),
('Carla Menezes', 'carla.menezes@example.com', 'uploads/cvs/carla_menezes.pdf', 'Python, Flask, Pandas, Machine Learning', '3 anos em ciência de dados'),
('Felipe Andrade', 'felipe.andrade@example.com', 'uploads/cvs/felipe_andrade.pdf', 'JavaScript, React, Node.js, Docker', '4 anos em front e backend'),
('Patrícia Gomes', 'patricia.gomes@example.com', 'uploads/cvs/patricia_gomes.pdf', 'Python, FastAPI, MySQL, AWS', '5 anos em backend e cloud');