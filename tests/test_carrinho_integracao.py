import sqlite3
import pytest
import sys
import os

# Garante que o pacote 'app' é encontrado no Windows/Linux
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.carrinho_db import (
    criar_tabela,
    adicionar_item,
    listar_itens,
    calcular_total,
    limpar_carrinho,
)

# =====================================================================
# FIXTURE — Banco de dados isolado por teste
# =====================================================================

@pytest.fixture
def db():
    """
    O banco :memory: garante isolamento total pois existe apenas na RAM.
    Ele é criado antes de cada teste e destruído ao fechar a conexão.
    """
    conn = sqlite3.connect(":memory:") 
    criar_tabela(conn)
    yield conn
    conn.close()

# =====================================================================
# GRUPO 1 — Testes de Inserção e Persistência
# =====================================================================

def test_item_persiste_no_banco(db):
    # Arrange: insere um item
    adicionar_item(db, "Teclado", 250.0, 1)
    
    # Act: recupera os itens
    itens = listar_itens(db)
    
    # Assert: verifica se os dados estão corretos
    assert len(itens) == 1
    assert itens[0]['nome'] == "Teclado"
    assert itens[0]['preco'] == 250.0

def test_multiplos_itens_persistem(db):
    # Arrange: insere 3 itens distintos
    adicionar_item(db, "Monitor", 900.0, 1)
    adicionar_item(db, "Mouse", 150.0, 1)
    adicionar_item(db, "Cabo HDMI", 40.0, 1)
    
    # Act: lista os itens
    itens = listar_itens(db)
    
    # Assert: exatamente 3 itens retornados
    assert len(itens) == 3

def test_preco_negativo_lanca_value_error(db):
    # Assert: ValueError deve ser lançado
    with pytest.raises(ValueError):
        adicionar_item(db, "Item Errado", -10.0, 1)

# =====================================================================
# GRUPO 2 — Testes de Cálculo de Total
# =====================================================================

def test_carrinho_vazio_retorna_zero(db):
    # Act + Assert: calcular_total retorna 0.0
    assert calcular_total(db) == 0.0

def test_total_considera_quantidade(db):
    # Arrange: insere 3 unidades de R$ 50,00
    adicionar_item(db, "Mousepad", 50.0, 3)
    
    # Act
    total = calcular_total(db)
    
    # Assert: total == 150.0
    assert total == 150.0

def test_total_multiplos_itens(db):
    # Arrange: 3 itens com preços e quantidades diferentes
    adicionar_item(db, "A", 10.0, 2) # 20
    adicionar_item(db, "B", 30.0, 1) # 30
    adicionar_item(db, "C", 5.0, 2)  # 10
    
    # Assert: total == soma correta (60.0)
    assert calcular_total(db) == 60.0

# =====================================================================
# GRUPO 3 — Testes de Limpeza do Carrinho
# =====================================================================

def test_limpar_remove_todos_os_itens(db):
    # Arrange: adiciona 2 itens
    adicionar_item(db, "Produto 1", 10.0, 1)
    adicionar_item(db, "Produto 2", 20.0, 1)
    
    # Act: limpa o carrinho
    limpar_carrinho(db)
    
    # Assert: listar_itens retorna vazio e total retorna 0.0
    assert listar_itens(db) == []

def test_pode_adicionar_apos_limpar(db):
    # Arrange: adiciona, limpa, adiciona de novo
    adicionar_item(db, "Item Antigo", 100.0, 1)
    limpar_carrinho(db)
    adicionar_item(db, "Item Novo", 50.0, 1)
    
    # Act
    itens = listar_itens(db)
    
    # Assert: somente o último item existe
    assert len(itens) == 1
    assert itens[0]['nome'] == "Item Novo"