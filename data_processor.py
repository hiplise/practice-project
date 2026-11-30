# Модуль валидации клиентских данных
# Версия 1.0

def validate_inn(inn):
    """Проверка ИНН клиента (10 или 12 цифр)"""
    if not inn.isdigit():
        return False
    return len(inn) in (10, 12)

def check_payment_amount(amount):
    """Проверка, что сумма платежа положительная"""
    try:
        val = float(amount)
        return val > 0
    except ValueError:
        return False

if __name__ == "__main__":
    test_inn = "770123456789"
    test_amount = "15000.50"
    
    print(f"Проверка ИНН {test_inn}: {validate_inn(test_inn)}")
    print(f"Проверка суммы {test_amount}: {check_payment_amount(test_amount)}")
