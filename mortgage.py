def calculate_payment(principal, annual_rate, years):
    """Ежемесячный аннуитетный платеж по ипотеке."""
    if principal <= 0:
        raise ValueError("Сумма кредита должна быть больше нуля")
    if annual_rate < 0:
        raise ValueError("Ставка не может быть отрицательной")
    if years <= 0:
        raise ValueError("Срок должен быть больше нуля")
    months = years * 12
    monthly_rate = annual_rate / 100 / 12
    if monthly_rate == 0:
        return principal / months
    k = monthly_rate * (1 + monthly_rate) ** months
    return principal * k / ((1 + monthly_rate) ** months - 1)


def total_payment(principal, annual_rate, years):
    return calculate_payment(principal, annual_rate, years) * years * 12


def overpayment(principal, annual_rate, years):
    return total_payment(principal, annual_rate, years) - principal
