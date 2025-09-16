# Análise Preditiva com Bancos NoSQL

## Objetivo

Este projeto apresenta uma análise sobre a utilização de bancos de dados NoSQL como repositório para pipelines de Análise Preditiva, incluindo conceitos, exemplos práticos e justificativas técnicas.

## Estrutura do Projeto

- `docs/` - Documentação e relatórios
- `database/` - Modelos e scripts de banco de dados
- `examples/` - Exemplos de manipulação de dados
- `notebooks/` - Jupyter notebooks com análises

## Domínio de Problema

**Sistema de Recomendação para E-commerce** - Classificação e predição de preferências de clientes para personalização de ofertas e aumento de conversão.

## Tecnologias Utilizadas

- MongoDB (NoSQL Document Store)
- PostgreSQL (Relacional)
- Python 3.8+
- Jupyter Notebooks

## Instalação Rápida

### 1. Instalar Dependências

```bash
# Opção 1: Script automático (recomendado)
python install_dependencies.py

# Opção 2: Manual
pip install -r requirements_minimal.txt

# Opção 3: Individual
pip install pymongo psycopg2-binary pandas numpy matplotlib seaborn scikit-learn jupyter
```

### 2. Popular MongoDB com Dados Ricos

```bash
# Popular MongoDB com dados realistas para análises mais interessantes
python examples/populate_mongodb.py
```

### 3. Executar Exemplos

```bash
# Análises Completas (RECOMENDADO)
python examples/mongodb_operations.py    # MongoDB com análises descritiva, diagnóstica e preditiva
python examples/postgresql_operations.py # PostgreSQL com análises descritiva, diagnóstica e preditiva

# Jupyter Notebook
jupyter notebook notebooks/
```

### 4. Tipos de Análise Implementados

**📊 Análise Descritiva (O que aconteceu?)**:

- Estatísticas gerais de usuários/clientes
- Métricas de produtos e pedidos
- Distribuições e tendências históricas

**🔍 Análise Diagnóstica (Por que aconteceu?)**:

- Fatores que influenciam churn
- Causas de conversão/abandono
- Correlações entre variáveis

**🔮 Análise Preditiva (O que vai acontecer?)**:

- Predição de churn de clientes
- Previsão de demanda de produtos
- Cálculo de Lifetime Value (LTV)

## Solução de Problemas

**Erro com Python 3.12**: Use `requirements_minimal.txt` ou o script `install_dependencies.py`
