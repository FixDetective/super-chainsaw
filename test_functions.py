from main import is_balanced

def test_is_balanced():
    """
    Проверяем, что функция is_balanced() правильно проверяет сбалансированность скобок
    """
    assert is_balanced("(((([{}]))))") == "Сбалансированно"
    assert is_balanced("[([])((([[[]]])))]{()}") == "Сбалансированно"
    assert is_balanced("{{[()]}}") == "Сбалансированно"
    assert is_balanced("}{}") == "Несбалансированно"
    assert is_balanced("{{[(])]}}") == "Несбалансированно"
    assert is_balanced("[[{())}]") == "Несбалансированно"

