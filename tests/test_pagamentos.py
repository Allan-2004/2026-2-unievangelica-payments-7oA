import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10
    
    # Act
    resultado = calcular_desconto(valor, percentual)
    
    # Assert
    assert resultado == 90

def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100.0
    dias_atraso = 5
    dias_ok = 0
    
    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)
    
    # Assert
    assert resultado_com_atraso == 105.0 
    assert resultado_sem_atraso == 100.0

def test_validar_metodo_pagamento_aceitos():
    
    # Arrange
    metodo_1 = "pix"
    metodo_2 = "boleto" 
    
    # Act
    resultado_1 = validar_metodo_pagamento(metodo_1)
    resultado_2 = validar_metodo_pagamento(metodo_2)
    
    # Assert
    assert resultado_1 is True
    assert resultado_2 is True

def test_validar_metodo_pagamento_rejeitado():
    # Arrange
    metodo_invalido = "cheque"
    
    # Act
    resultado = validar_metodo_pagamento(metodo_invalido)
    
    # Assert
    assert resultado is False

def test_processar_reembolso_limite_exato():
    # Arrange
    valor_pago = 200.00
    valor_reembolso = 200.00
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado != -1  # Caso de Valor Limite

def test_processar_reembolso_estouro_fronteira():
    # Arrange
    valor_pago = 200.00
    valor_reembolso = 201.00
    
    # Act
    resultado = processar_reembolso(valor_pago, valor_reembolso)
    
    # Assert
    assert resultado == -1  # Caso de Valor Limite