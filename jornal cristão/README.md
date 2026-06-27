# Volt News - Jornal Cristão Automatizado

## Sobre o Projeto
Projeto de jornal cristão automatizado, privado e seguro que se atualiza todos os dias às 07:00 (horário de Brasília).

## Estrutura do Projeto
```
Volt News/
├── index.html              # Frontend com login e layout do jornal
├── robot_jornalista.py     # Script Python para coleta e processamento de notícias
├── requirements.txt        # Dependências do Python
├── .env.example           # Modelo de arquivo de variáveis de ambiente
└── .github/
    └── workflows/
        └── cron.yml        # Workflow do GitHub Actions para automação
```

## Como Configurar

### 1. Obtenha as Chaves de API
- **Serper API**: Crie uma conta em https://serper.dev e gere sua chave
- **OpenAI API**: Crie uma conta em https://platform.openai.com e gere sua chave

### 2. Configure as Variáveis de Ambiente
- Copie o arquivo `.env.example` para `.env`:
  ```powershell
  Copy-Item .env.example .env
  ```
- Abra o arquivo `.env` e cole suas chaves de API:
  ```
  SERPER_API_KEY=sua_chave_serper
  OPENAI_API_KEY=sua_chave_openai
  ```

### 3. Altere a Senha do Login (opcional, mas recomendado!)
- Abra o arquivo `index.html` e altere o valor da variável `CORRECT_PASSWORD`:
  ```javascript
  const CORRECT_PASSWORD = "sua_senha_segura_aqui";
  ```

### 4. Suba o Projeto para o GitHub

1. **Crie um repositório no GitHub**: Acesse https://github.com/new e crie um novo repositório chamado `Volt News`
2. **Inicialize o Git no seu diretório local**:
   ```powershell
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/volt-news.git
   git push -u origin main
   ```
   *(Substitua SEU_USUARIO pelo seu nome de usuário no GitHub)*

3. **Configure os Segredos no GitHub**:
   - Acesse seu repositório no GitHub
   - Vá para `Settings` > `Secrets and variables` > `Actions`
   - Clique em `New repository secret` e adicione:
     - `SERPER_API_KEY` com o seu valor
     - `OPENAI_API_KEY` com o seu valor

## Funcionamento

- O GitHub Actions executará automaticamente todos os dias às 10:00 UTC (07:00 Brasília)
- Você também pode executar manualmente acessando seu repositório > `Actions` > `Atualizar Volt News` > `Run workflow`
- O script coleta notícias cristãs, processa com IA, atualiza o index.html e faz commit automático

## Tecnologias Utilizadas
- HTML/CSS/JavaScript
- Python
- GitHub Actions
- Serper API (para busca de notícias)
- OpenAI API (para processamento de texto)
