# 💰 Minhas Finanças

App web para organizar finanças pessoais: controlar receitas, despesas, agendamentos e metas de economia.

Feito em Python + Django, como projeto de estudo e portfólio.

## ✨ Funcionalidades

- ➕ Cadastrar transações (receitas e despesas)
- 📊 Relatório com receitas, despesas e saldo
- 📅 Agendamentos com Efetivar - vira transação no relatório
- 💰 Saldo Atual (até hoje) e Saldo Previsto (com o futuro)
- 🎯 Metas com barra de progresso e adicionar valor
- 📋 Log de lançamentos
- 🎨 Templates com base.html para reaproveitar CSS

## 🛠️ Tecnologias

- Python
- Django
- SQLite
- HTML / CSS

## ▶️ Como rodar

```bash
# 1. Criar e ativar a venv
python -m venv venv
venv\Scripts\activate

# 2. Instalar dependências
pip install django

# 3. Criar o banco
python manage.py migrate

# 4. Rodar o servidor
python manage.py runserver

Depois abre no navegador: http://127.0.0.1:8000/api/

📁 Estrutura

financas/
├── templates/financas/
│   ├── base.html
│   ├── home.html
│   ├── relatorio.html
│   ├── saldo.html
│   └── ...
├── models.py
├── views.py
└── urls.py
