from atividade import calcular_total
from atividade import validar_pedido
import pytest 

def test_funcao_calcular():
    assert calcular_total(6,9) == 54

def test_funcao_valida(): 
    assert validar_pedido ("Pão de Queijo",2,5) == "Pedido Valido"

def test_funcao_valida_pedido_item_pedido_invalidado():
    assert validar_pedido("",6, 8) == "Item inválido"

def test_funcao_validar_pedido_invalida():
    assert validar_pedido("",0,0) == "Sem valor."

def test_funcao_validar_pedido_qnt_invalido():
    assert validar_pedido("Pão de Queijo", 0, 4) == "Item inválido"