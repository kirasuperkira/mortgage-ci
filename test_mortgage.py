import pytest
from app import app
from mortgage import calculate_payment, total_payment, overpayment


def test_zero_rate():
    assert calculate_payment(120000, 0, 10) == pytest.approx(1000.0)


def test_annuity_payment():
    assert calculate_payment(1000000, 12, 20) == pytest.approx(11010.86, abs=0.01)


def test_total_and_overpayment():
    total = total_payment(1000000, 12, 20)
    assert overpayment(1000000, 12, 20) == pytest.approx(total - 1000000)


@pytest.mark.parametrize("args", [(0, 10, 20), (100000, -1, 20), (100000, 10, 0)])
def test_invalid_values(args):
    with pytest.raises(ValueError):
        calculate_payment(*args)


def test_index_page():
    client = app.test_client()
    assert client.get("/").status_code == 200


def test_calculate_form():
    client = app.test_client()
    response = client.post("/", data={"amount": "1000000", "rate": "12", "years": "20"})
    assert response.status_code == 200
    assert "11010.86" in response.get_data(as_text=True)
