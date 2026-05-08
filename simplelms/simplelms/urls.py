from django.contrib import admin
from django.urls import path, include
from core import views


urlpatterns = [
path('', views.index, name='index'),
path('admin/', admin.site.urls),

path('insert-user/', views.insert_user),
path('users/', views.get_users),
path('user-stats/', views.user_stats),
path('user/<int:id>/', views.get_user),
path('update-user/<int:id>/', views.update_user),
path('delete-user/<int:id>/', views.delete_user),

path('courses/', views.course_with_teacher),
path('user-courses/<int:id>/', views.user_courses),
path('course-stat/', views.coursestat),

path('silk/', include('silk.urls', namespace='silk')),
]