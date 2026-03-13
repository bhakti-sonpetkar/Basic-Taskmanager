
from django.urls import path
from . import views

urlpatterns=[
path('',views.home),
path('signup/',views.signup),
path('login/',views.login_user),
path('dashboard/',views.dashboard),
path('create-task/',views.create_task),
path('tasks/',views.get_tasks),
path('complete/<int:id>/',views.complete_task),
path('delete/<int:id>/',views.delete_task),
path('logout/',views.logout_user),
]
