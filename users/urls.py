from django.urls import path

from users.views.user import UserProfileView, UserView, UserManageView



urlpatterns = [
    path("", UserProfileView.as_view()), 
    path("<int:id>", UserView.as_view()),
    path("register", UserManageView.as_view(), name='保存用户')
]


