# Модуль валидации и обработки клиентских данных
# Версия 1.2.0 (Добавлен расчет комиссии и маскировка счета)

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

def mask_account_number(account):
    """Маскировка номера счета для безопасности (оставляем только 4 последние цифры)"""
    if len(account) >= 4:
        return "*" * (len(account) - 4) + account[-4:]
    return account

def calculate_commission(amount, rate=0.01):
    """Расчет комиссии за перевод (по умолчанию 1%)"""
    return round(float(amount) * rate, 2)

if __name__ == "__main__":
    test_inn = "770123456789"
    test_amount = "15000.50"
    test_account = "40817810099910004312"
    
    print(f"Проверка ИНН {test_inn}: {validate_inn(test_inn)}")
    print(f"Проверка суммы {test_amount}: {check_payment_amount(test_amount)}")
    print(f"Маскировка счета {test_account}: {mask_account_number(test_account)}")
    print(f"Комиссия за перевод: {calculate_commission(test_amount)} руб.")
