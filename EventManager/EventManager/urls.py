"""
URL configuration for EventManager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Manager.views import home_page, login_view, register_view, logout_view, editor_3d, load_scene_api, save_scene_api, delete_scene_api, load_scenes_api, my_scenes_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page, name = 'home'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('logout/', logout_view, name='logout'),
    path('3d-editor/',editor_3d, name='3d_editor'),
    path('my-scenes/', my_scenes_view, name='my_scenes'),
    path('api/save-scene/', save_scene_api, name='save_scene_api'),
    path('api/load-scenes/', load_scenes_api, name='load_scenes_api'),
    path('api/load-scene/<int:scene_id>/', load_scene_api, name='load_scene_api'),
    path('api/delete-scene/<int:scene_id>/', delete_scene_api, name='delete_scene_api'),
]

