# Projeto RH — Instruções para rodar localmente

Este README mostra passos mínimos para ativar o ambiente, instalar dependências, configurar variáveis e executar a API Flask no Windows (PowerShell).

Pré-requisitos
- Python 3.8+ instalado
- MySQL (ou MariaDB) disponível se quiser testar o endpoint que usa o banco

1) Criar/ativar ambiente virtual (PowerShell)

Se você ainda não tiver um `venv` no diretório do projeto:

```powershell
python -m venv venv
```

Ativar (PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
# Se sua política de execução bloquear, execute no PowerShell como administrador:
# Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
# ou ative via o script batch (cmd): .\venv\Scripts\activate.bat
```

2) Instalar dependências

```powershell
pip install -r requirements.txt
```

# Projeto RH — instruções rápidas para rodar em outra máquina (Windows)

Este README mostra um passo-a-passo mínimo para abrir o projeto em outra máquina com Windows e executar a API Flask.

Resumo curto
- Requisitos mínimos: Python 3.x, MySQL (ou MariaDB) se você quiser usar o banco, e o código do repositório.
- Passos: criar venv → ativar → instalar dependências → configurar `.env` → criar banco (se necessário) → rodar `app`.

Pré-requisitos
- Python 3.8+ instalado (recomendo usar o mesmo minor/patch usado em desenvolvimento quando possível).
- MySQL/MariaDB disponível localmente ou acessível em rede (se você usar o banco). Se não for usar banco, o app ainda inicia mas alguns endpoints podem falhar.

Passo a passo (PowerShell)

1) Clone o repositório ou copie os arquivos para a máquina de destino.

2) Abra PowerShell e vá para a pasta do projeto:

```powershell
cd C:\caminho\para\projeto_rh
```

3) Crie e ative o ambiente virtual:

```powershell
py -3 -m venv venv
& .\venv\Scripts\Activate.ps1
# Se a política do PowerShell bloquear scripts, rode como administrador:
# Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

4) Instale as dependências:

```powershell
& .\venv\Scripts\python.exe -m pip install -U pip
& .\venv\Scripts\python.exe -m pip install -r requirements.txt
```

Observação: em algumas versões do Windows/Python a instalação de `reportlab` pode exigir o Visual C++ Build Tools. Se a instalação falhar com erro pedindo "Microsoft Visual C++ 14.0 or greater", instale o componente "Desktop development with C++" (Visual Studio Build Tools) ou use Docker (ver seção abaixo).

5) Crie/edite o arquivo `.env` na raiz do projeto com as credenciais do banco (exemplo):

```
DB_HOST=localhost
DB_USER=root
DB_PASS=trocasenha
DB_NAME=banco_talentos
FLASK_ENV=development
```

6) (Opcional) Criar o esquema mínimo no MySQL

Se você não tiver o schema, crie as tabelas principais (exemplo mínimo):

```sql
CREATE DATABASE IF NOT EXISTS banco_talentos;
USE banco_talentos;

CREATE TABLE IF NOT EXISTS candidatos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(255),
  email VARCHAR(255),
  arquivo_cv VARCHAR(1024),
  texto_cv TEXT,
  habilidades TEXT,
  experiencia TEXT
);

CREATE TABLE IF NOT EXISTS historico_buscas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  vaga VARCHAR(255),
  requisitos TEXT,
  resultados TEXT,
  usuario VARCHAR(100),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

Você pode rodar esse SQL no MySQL Workbench, phpMyAdmin, ou pela linha de comando `mysql -u root -p < schema.sql`.

7) Rodar a aplicação

Após o venv ativado, há duas opções:

- Usar o wrapper criado (recomendado para comodidade):

```powershell
app
# ou, se preferir o caminho explícito
.\app.bat
```

- Ou rodar diretamente com Python:

```powershell
& .\venv\Scripts\python.exe app.py
```

Abra no navegador: http://127.0.0.1:5000/

8) Testar o endpoint `/match` (exemplo PowerShell):

```powershell
$payload = @{ vaga = 'Desenvolvedor'; requisitos = @('Python','Flask') } | ConvertTo-Json
Invoke-RestMethod -Method POST -Uri http://127.0.0.1:5000/match -Body $payload -ContentType 'application/json'
```

Troubleshooting rápido
- `ModuleNotFoundError`: confirme que o venv está ativado e que `pip install -r requirements.txt` rodou com sucesso.
- Erro ao instalar `reportlab`: instale Visual C++ Build Tools (Desktop development with C++) ou use Docker para evitar build em Windows.
- `ConnectionRefused` ao acessar http://127.0.0.1:5000: confirme que o Flask foi iniciado no terminal (procure "Running on http://127.0.0.1:5000") e que firewall/antivírus não bloqueou o Python.
- Erros de MySQL: confirme que `DB_HOST/USER/PASS/DB_NAME` estão corretos e que o serviço MySQL está rodando.

Tornar o projeto mais portátil (opções)
- Docker (recomendado): posso adicionar um `Dockerfile` e `docker-compose.yml` que criam a aplicação e um container MySQL; assim a outra máquina só precisa ter Docker instalado.
- Script de setup (PowerShell): criar `setup.ps1` que automatiza criação de venv, instalação e cópia do `.env.example` para `.env`.

Segurança
- Não comprometa senhas em repositórios. Guarde `.env` localmente e mantenha-o no `.gitignore`.

Arquivos principais
- `app.py` — servidor Flask
- `resume_matcher.py` — lógica de pontuação/matching
- `utils_pdf.py` — extração de texto de PDFs

Se quiser, eu adiciono o Docker Compose e um arquivo `schema.sql` pronto — diga "Docker" que eu crio os arquivos e testo localmente (no repositório). 
