import uuid
from django.db import models


class Users(models.Model):
    id = models.UUIDField(verbose_name="主键id", primary_key=True, default=uuid.uuid4)
    username = models.CharField(verbose_name="用户名", max_length=30)
    password = models.CharField(verbose_name="密码", max_length=60)
    create_time = models.DateTimeField(verbose_name="创建时间", auto_now_add=True)
    update_time = models.DateTimeField(verbose_name="最后操作时间", auto_now=True)

    class Meta:
        db_table = "users"
        indexes = [models.Index(fields=["username"], name="idx_users_username")]
