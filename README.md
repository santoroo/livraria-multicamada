# Livraria Multicamada — Exercício 3 (Lab 7)

Aplicação web de livraria implementada com **Arquitetura Multicamada (N-Tier)** usando Python e Flask.

**Disciplina:** Engenharia de Software — Mackenzie  
**Exercício:** Lab 7 — Exercício 3 (Arquitetura Multicamada)

---

## Nova Feature: Avaliação de Livros ★

Usuários podem avaliar livros com 1 a 5 estrelas diretamente na página de detalhe.  
A média das avaliações é calculada e exibida nos cards, na listagem e nos destaques da home.

---

## Arquitetura Multicamada (4 camadas)

```
┌─────────────────────────────────────────────────────────────┐
│  Camada 1 — Apresentação (Presentation)                     │
│  app/templates/   →  HTML + Jinja2 (o que o usuário vê)     │
├─────────────────────────────────────────────────────────────┤
│  Camada 2 — Controle (Controller)                           │
│  app/controllers/ →  Rotas Flask, recebe Request/Response   │
│                       sem lógica de negócio                 │
├─────────────────────────────────────────────────────────────┤
│  Camada 3 — Serviço (Service / Business Logic)              │
│  app/services/    →  Regras de negócio, orquestra repos     │
│                       (ex: validar reserva, calcular média) │
├─────────────────────────────────────────────────────────────┤
│  Camada 4 — Acesso a Dados (Repository)                     │
│  app/repositories/ → Lê/escreve arquivos JSON               │
│  app/models/       → Classes de dados puras (DTOs)          │
└─────────────────────────────────────────────────────────────┘
```

**Fluxo:** `Usuário → Controller → Service → Repository → dados → Repository → Service → Controller → View → Usuário`

> A View nunca acessa Service ou Repository diretamente.  
> O Controller nunca acessa o Repository diretamente — sempre passa pelo Service.

---

## Estrutura de Pastas

```
app/
├── models/                    ← classes de dados (DTOs)
│   ├── book.py
│   ├── reservation.py
│   ├── rating.py              ← novo (feature de avaliação)
│   └── bookstore.py
├── repositories/              ← Camada 4: acesso a dados
│   ├── book_repository.py
│   ├── reservation_repository.py
│   └── rating_repository.py   ← novo
├── services/                  ← Camada 3: regras de negócio
│   ├── book_service.py
│   ├── reservation_service.py
│   ├── rating_service.py      ← novo
│   └── bookstore_service.py
├── controllers/               ← Camada 2: rotas HTTP
│   ├── bookstore_controller.py
│   ├── book_controller.py
│   ├── reservation_controller.py
│   └── rating_controller.py   ← novo
└── templates/                 ← Camada 1: apresentação
    ├── base.html
    ├── index.html
    ├── bookstore/info.html
    ├── books/list.html
    ├── books/detail.html
    └── reservations/new.html + confirmation.html

static/css/style.css
data/books.json
data/reservations.json
data/ratings.json              ← novo
run.py
```

---

## Como rodar

### Pré-requisitos
- Python 3.10 ou superior
- pip

### Passos

```bash
# 1. Clone o repositório
git clone https://github.com/santoroo/livraria-multicamada.git
cd livraria-multicamada

# 2. Instale a dependência
pip install flask

# 3. Inicie o servidor
python run.py
```

Abra o navegador em **http://127.0.0.1:5000**

> Não é necessário banco de dados. Os dados são persistidos em `data/*.json`.

---

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Página inicial com destaques por avaliação |
| GET | `/info` | Informações e horários da livraria |
| GET | `/books/` | Listagem com filtro por categoria |
| GET | `/books/search?q=&by=` | Busca por título, autor ou categoria |
| GET | `/books/<id>` | Detalhe do livro + avaliação + sugestões |
| GET | `/reservations/new/<id>` | Formulário de reserva |
| POST | `/reservations/` | Confirma a reserva |
| GET | `/reservations/<id>` | Visualiza reserva |
| POST | `/reservations/<id>/cancel` | Cancela reserva |
| POST | `/ratings/` | Registra avaliação (1–5 estrelas) |

---

## Tecnologias

- **Python 3** + **Flask** — backend e roteamento
- **Jinja2** — templates HTML
- **CSS puro** — estilização
- **JSON** — persistência de dados
