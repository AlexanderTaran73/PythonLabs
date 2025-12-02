class Customer:
    def __init__(self, full_name, device_type, browser, sex, age, bill, region):
        self.full_name = full_name.strip()
        self.device_type = device_type.strip()
        self.browser = browser.strip()
        self.sex = sex.strip()
        try:
            self.age = int(age)
        except Exception:
            self.age = None
        try:
            self.bill = int(bill)
        except Exception:
            self.bill = bill

        self.region = region.strip()

    def _gender_phrase(self):
        if self.sex.lower() == "male":
            return "мужского пола"
        if self.sex.lower() == "female":
            return "женского пола"
        return "неопределённого пола"

    def _verb(self):
        if self.sex.lower() == "male":
            return "совершил"
        if self.sex.lower() == "female":
            return "совершила"
        return "совершил(а)"

    def _device_word(self):
        mapping = {
            "mobile": "мобильного",
            "tablet": "планшетного",
            "laptop": "ноутбучного",
            "desktop": "настольного",
        }
        return mapping.get(self.device_type.lower(), self.device_type)

    def to_description(self):
        age_part = f", {self.age} лет" if self.age is not None else ""
        return (
            f"Пользователь {self.full_name} {self._gender_phrase()}{age_part} "
            f"{self._verb()} покупку на {self.bill} у.е. "
            f"с {self._device_word()} браузера {self.browser}. "
            f"Регион, из которого совершалась покупка: {self.region}."
        )