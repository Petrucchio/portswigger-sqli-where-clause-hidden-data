# Laboratório didático: SQL Injection em filtro de categoria

Réplica simplificada do laboratório da PortSwigger *"SQL injection vulnerability
in WHERE clause allowing retrieval of hidden data"*, feita com Flask + SQLite,
para estudo local.

⚠️ **Uso exclusivo para aprendizado em ambiente controlado.** O código concatena
strings diretamente na query SQL de propósito — não use esse padrão em
aplicações reais.

## Estrutura

```
sqli_lab/
├── app.py               # aplicação Flask com a rota vulnerável /filter
├── db.py                # cria e popula o banco lab.db
└── templates/
    └── index.html        # template de exibição dos produtos
```

## Como executar

1. (Recomendado) crie um ambiente virtual:
   ```bash
   python -m venv venv
   ```

   Depois, ative o ambiente virtual de acordo com o seu sistema/terminal:

   - **Linux / macOS (bash ou zsh):**
     ```bash
     source venv/bin/activate
     ```

   - **Windows — PowerShell:**
     ```powershell
     venv\Scripts\Activate.ps1
     ```
     Se aparecer um erro dizendo que a execução de scripts está desabilitada,
     rode o comando abaixo e tente ativar novamente:
     ```powershell
     Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
     ```

   - **Windows — Prompt de Comando (cmd.exe):**
     ```cmd
     venv\Scripts\activate.bat
     ```

   Em todos os casos, você saberá que funcionou quando `(venv)` aparecer no
   início da linha do terminal.

2. Instale o Flask:
   ```bash
   pip install flask
   ```

3. Crie e popule o banco de dados (gera o arquivo `lab.db`):
   ```bash
   python db.py
   ```

4. Inicie o servidor:
   ```bash
   python app.py
   ```

5. Acesse no navegador: `http://127.0.0.1:5000/`

## Testando a vulnerabilidade

A consulta executada em `/filter` é montada assim:

```python
query = f"SELECT * FROM products WHERE category = '{categoria}' AND released = 1"
```

Alguns payloads para exploração (digite no campo de categoria ou direto na URL):

- Comentar o resto da query e ignorar o `AND released = 1`:
  ```
  /filter?category=Gifts'--
  ```
  Isso revela também os produtos com `released = 0` da categoria "Gifts".

- Forçar a condição a ser sempre verdadeira (retorna todos os produtos, de
  todas as categorias, liberados ou não):
  ```
  /filter?category=Gifts' OR '1'='1
  ```

A página exibe, para fins didáticos, a consulta SQL exatamente como foi
executada, então dá pra acompanhar visualmente o efeito de cada payload.

## Observação sobre o conteúdo

Não verifiquei se a estrutura corresponde 100% ao laboratório oficial da
PortSwigger (posso ter tomado liberdades didáticas na modelagem das tabelas e
nos nomes dos produtos) — recomendo comparar com o laboratório real na
plataforma Web Security Academy caso o objetivo seja replicar o exercício
oficial com fidelidade total.
