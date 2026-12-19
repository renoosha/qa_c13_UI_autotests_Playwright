from playwright.sync_api import expect

class OrderFormHelper:
    def __init__(self, page):
        self.page = page

    def go_to_page(self):
        self.page.goto("https://qa-scooter.praktikum-services.ru/order")

    def fill_personal_data(self, name="Михаил", last_name="Смирнов"):
        self.page.get_by_role("textbox", name="Имя").fill(name)
        self.page.get_by_role("textbox", name="Фамилия").fill(last_name)

    def fill_address(self, address="Москва, Лиственничная аллея 12"):
        self.page.get_by_placeholder("Адрес: куда привезти заказ").fill(address)

    def fill_metro_station(self):
        metro_input = self.page.get_by_placeholder("* Станция метро")
        metro_input.click()
        metro_input.fill("Тимирязевская")
        self.page.locator(".select-search__select").get_by_text("Тимирязевская").click()

    def fill_phone(self, phone="+79299991133"):
        self.page.get_by_placeholder("Телефон: на него позвонит курьер").fill(phone)

    def submit_form(self):
        self.page.get_by_role("button", name="Далее").click()

    def place_successful_order(self):
        self.go_to_page()
        self.fill_personal_data()
        self.fill_address()
        self.fill_metro_station()
        self.fill_phone()
        self.submit_form()
        expect(self.page.get_by_text("Про аренду")).to_be_visible()

        date_input = self.page.get_by_placeholder("* Когда привезти самокат")
        date_input.fill("31.12.2026")
        date_input.press("Enter")
        self.page.locator(".Dropdown-placeholder").click()
        self.page.get_by_role("option", name="двое суток").click()
        self.page.get_by_role("checkbox", name="серая безысходность").click()
        self.page.get_by_role("button", name="Заказать").nth(1).click()
        self.page.get_by_role("button", name="Да", exact=True).click()

    def submit_with_empty_name(self, last_name="Смирнов", address="Москва, Лиственничная аллея 12", phone="+79299991133"):
        self.go_to_page()
        self.fill_personal_data(name="", last_name=last_name)
        self.fill_address(address)
        self.fill_metro_station()
        self.fill_phone(phone)
        self.submit_form()

    def submit_with_invalid_phone(self, name="Михаил", last_name="Смирнов", address="Москва, Лиственничная аллея 12"):
        self.go_to_page()
        self.fill_personal_data(name, last_name)
        self.fill_address(address)
        self.fill_metro_station()
        self.fill_phone("101")
        self.submit_form()