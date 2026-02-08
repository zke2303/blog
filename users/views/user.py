from rest_framework.views import APIView
from rest_framework.request import Request

from common.result.result import success

from users.serializers.users import UserProfileSerializer, UserSerializer, UserManageSerializer

class UserProfileView(APIView):
    def get(self, request: Request):
        """
        获取所有的用户信息

        Args:
            request (Request): 
        """
        return success(UserProfileSerializer.profile(request.user))
        

class UserView(APIView):
    def get(self, request: Request, *args, **kwargs):
        """
        查询用户信息
        Args:
            request (Request): 用户id
        """
        return success(UserSerializer.get_user(kwargs.get('id', 0)))
    
class UserManageView(APIView):
    def post(self, request: Request, *args, **kwargs):
        """
        添加用户

        Args:
            request (Request): 
        """
        return success(UserManageSerializer().save(request.data))