from playwright.sync_api import expect
from helpers.order_form import OrderFormHelper


def test_successful_order(page):

    """Позитивный сценарий: все поля заполнены корректно — заказ оформлен."""

    helper = OrderFormHelper(page)
    helper.place_successful_order()
    expect(page.get_by_text("Заказ оформлен")).to_be_visible()


def test_empty_required_field(page):
    """Негативный сценарий: обязательное поле «Имя» пустое — ошибка валидации."""

    helper = OrderFormHelper(page)
    helper.submit_with_empty_name()
    expect(page.get_by_text("Введите корректное имя")).to_be_visible()


def test_invalid_phone_format(page):
    """Негативный сценарий: телефон в неверном формате — ошибка валидации."""

    helper = OrderFormHelper(page)
    helper.submit_with_invalid_phone()
    expect(page.get_by_text("Введите корректный номер")).to_be_visible()
