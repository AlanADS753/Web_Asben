🌐 ONG Asben - Portal de Cadastro (Web)
Este repositório contém a interface web da ONG Asben, desenvolvida para modernizar a coleta de dados em Carapicuíba, SP. O objetivo principal é permitir que o próprio beneficiário realize seu pré-cadastro, eliminando o uso de fichas de papel e o trabalho manual de digitação em planilhas de Excel.

🚀 Funcionalidades
Formulário Digital: Coleta de Nome, CPF e Data de Nascimento de forma estruturada.

Upload de Foto: Captura da foto da carteirinha ou do rosto do beneficiário diretamente pelo navegador.

Integração em Nuvem: Envio imediato dos dados para o banco de dados PostgreSQL no Supabase.

Interface Responsiva: Otimizada para ser acessada tanto por computadores quanto por celulares.

🛠️ Tecnologias Utilizadas
Python / Flask: Micro-framework para o backend da aplicação.

HTML5 / CSS3: Estrutura e estilização do formulário.

JavaScript (Fetch API): Para envio assíncrono dos dados sem recarregar a página.

Supabase: Backend as a Service para persistência de dados e armazenamento de imagens.

📂 Estrutura do Projeto
Plaintext
├── static/
│   └── style.css       # Estilização visual do portal
├── templates/
│   └── index.html      # Estrutura do formulário de cadastro
├── app.py              # Servidor Flask e rotas da aplicação
├── database.py         # Classe de conexão e lógica com o Supabase
└── .env                # Variáveis de ambiente (Chaves do Supabase)

⚙️ Como Executar o Projeto
Clone o repositório:

Bash
git clone https://github.com/Sidney00131/ong-asben-web.git
Instale as dependências:

Bash
pip install flask supabase python-dotenv Pillow
Configure as credenciais:
Crie um arquivo .env na raiz do projeto com suas chaves do Supabase:

Snippet de código
SUPABASE_URL=sua_url_aqui
SUPABASE_KEY=sua_chave_aqui
Inicie o servidor:

Bash
python app.py
Acesse em seu navegador: http://127.0.0.1:5000

📈 Impacto no Processo
Antes da implementação deste portal, o fluxo dependia de preenchimento manual em papel, o que gerava lentidão e erros de transcrição. Com esta solução, o tempo de entrada de dados foi reduzido em 80%, garantindo que a informação chegue ao banco de dados de forma íntegra e segura.

Desenvolvido por Alan Vieira.
Análise e Desenvolvimento de Sistemas - UNIFECAF.