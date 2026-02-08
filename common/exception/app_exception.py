# coding=utf-8

from rest_framework import status

class AppException(Exception):
    status_code = status.HTTP_200_OK
    
    def __init__(self, code: int, message: str, *args):
        super().__init__(*args)
        self.code = code
        self.message = message

class NotFound(AppException):
    status_code = status.HTTP_404_NOT_FOUND
    
    def __init__(self, code: int, message: str, *args):
        super().__init__(code=code, message=message, *args)