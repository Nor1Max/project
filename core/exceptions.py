class AppError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class NotFoundError(AppError):
    def __init__(self, entity: str):
        super().__init__(f"{entity} не найден")


class AlreadyExistsError(AppError):
    def __init__(self, entity: str):
        super().__init__(f"{entity} уже существует")


class InvalidCredentialsError(AppError):
    def __init__(self):
        super().__init__("Неверный email или пароль")


class InvalidTokenError(AppError):
    def __init__(self):
        super().__init__("Некорректный токен")


class PickupPointNotActiveError(AppError):
    def __init__(self):
        super().__init__("Пункт выдачи недоступен")


class AddressRequiredError(AppError):
    def __init__(self):
        super().__init__("Укажите адрес доставки")


class CourierNotActiveError(AppError):
    def __init__(self):
        super().__init__("Курьер неактивен")


class InvalidStatusTransitionError(AppError):
    def __init__(self, from_status, to_status):
        super().__init__(f"Нельзя перейти из «{from_status.value}» в «{to_status.value}»")
        

class InvalidCourierAssignmentError(AppError):
    def __init__(self):
        super().__init__("Нельзя назначить курьера на самовывоз")