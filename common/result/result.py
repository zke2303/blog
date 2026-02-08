# coding=utf-8

from django.http import JsonResponse
from rest_framework import status

class Result(JsonResponse):
    charset = 'utf-8'
    """
        统一接口放回对象
    """
    def __init__(self, code=200, message='success', data=None, response_status=status.HTTP_200_OK, **kwargs):
        back_info_dict = {'code': code, 'message': message, 'data': data}
        super().__init__(data=back_info_dict, status=response_status, **kwargs)
        
        
def success(data, **kwargs):
    """获取一个成功响应的对象

    Args:
        data (dict): 接口响应数据
    Return:
        请求响应对象
    """
    return Result(data=data, **kwargs)

def error(message, **kwargs):
    """获取一个失败响应的对象

    Args:
        message (str): 错误提示
    Return:
        接口响应对象
    """
    return Result(message=message, **kwargs)