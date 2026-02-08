# coding=utf-8
from rest_framework.views import exception_handler
from common.exception.app_exception import NotFound, AppException
from common.result import result


def custom_handler_exception(exc: Exception, context):
    exc_class = exc.__class__
    response = exception_handler(exc, context)

    if issubclass(exc_class, AppException):
        assert isinstance(exc, AppException)
        return result.Result(
            code=exc.code, message=exc.message, response_status=exc.status_code
        )

    if response is None:
        return result.error(str(exc))
