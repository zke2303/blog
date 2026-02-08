from rest_framework import serializers
from common.exception.app_exception import NotFound, AppException
import uuid

from users.models.users import Users


class UserCreateResponse(serializers.ModelSerializer):
    """
        创建用户的序列化器
    """
    class Meta:
        fields = ['username', 'password']

class UserManageSerializer(serializers.ModelSerializer):
    class UserInstance(serializers.ModelSerializer):
        username = serializers.CharField(required=True, min_length=4, max_length=30)
        password = serializers.CharField(required=True, min_length=6, max_length=18)

    def save(self, data, with_valid=True):
        if with_valid:
            if not self.UserInstance(data=data).is_valid(raise_exception=True):
                raise AppException('400', '用户实例化失败')
            return self.UserInstance(instance=data).data

        
class UserSerializer(serializers.ModelSerializer):
    """
    处理用户信息的序列化器

    """
    @staticmethod
    def get_user(user_id: int):
        """根据 user_id 查询用户信息

        Args:
            user_id (int): 用户id

        Raises:
            NotFound: 资源不存在异常
            APIException: 未知异常

        Returns:
            json: 用户信息的json格式
        """
        try:
            user = Users.objects.get(id=user_id)
            return UserProfileResponse(instance=user).data
        except Users.DoesNotExist:
            raise NotFound(400, 'User not found')
        except Exception:
            raise AppException(500, 'Unknow error')

class UserProfileResponse(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ["id", "username", "create_time", "update_time"]


class UserProfileSerializer(serializers.ModelSerializer):
    """
    用户概述序列化器。

    用户获取当前登入用户的概述信息。
    """

    @staticmethod
    def profile(user: Users):
        """
        获取当前登入用户的概述信息
        Args:
            user (Users): 当前登入用户的基本信息

        Returns:
            str: 用户的概述信息
        """
        try:
            user = Users.objects.get(id=user.id)
            return UserProfileResponse(instalce=user).data
        except Users.DoesNotExist:
            raise NotFound('User not found')
        except Exception:
            raise APIException('Unknow error')
            
