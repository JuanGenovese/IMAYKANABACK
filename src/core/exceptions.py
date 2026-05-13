class DomainException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)

class ProductNotFoundException(DomainException):
    def __init__(self, message: str = "Producto no encontrado"):
        super().__init__(message, status_code=404)

class ProductNotAvailableException(DomainException):
    def __init__(self, message: str = "El producto ya no se encuentra disponible"):
        super().__init__(message, status_code=400)
