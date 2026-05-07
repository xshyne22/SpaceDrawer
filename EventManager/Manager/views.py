from django.shortcuts import render, redirect
from .models import Users
from django.contrib.auth.hashers import make_password, check_password
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import EventScene, Users

def home_page(request):
    context = {
        'user_name': request.session.get('user_name'),
        'user_email': request.session.get('user_email'),
        'user_role': request.session.get('user_role'),
    }
    return render(request, 'Manager/main/index.html', context)


        

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = Users.objects.filter(email=email).first()
        
        if user and check_password(password, user.password):
            request.session['user_email'] = user.email
            request.session['user_id'] = user.id
            request.session['user_role'] = user.role
            request.session['user_name'] = user.name 
            return redirect('home')
        else:
            return render(request, 'Manager/auth/login.html', {'error': 'Неверный email или пароль'})
    
    return render(request, 'Manager/auth/index.html')

def register_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role', 1)

        if Users.objects.filter(email=email).exists():
            return render(request, 'Manager/reg/index.html', {'error': 'Пользователь с таким email уже существует'})

        hashed_password = make_password(password)
        user = Users.objects.create(
            name = name,
            email = email,
            password = hashed_password,
            role = role
        )
        request.session['user_name'] = user.name
        request.session['user_email'] = user.email
        request.session['user_id'] = user.id
        request.session['user_role'] = user.role
        
        return redirect('home')
    
    return render(request, 'Manager/reg/index.html')

def logout_view(request):
    request.session.flush()
    return redirect('home')


def editor_3d(request):
    context = {
        'user_name': request.session.get('user_name'),
        'user_email': request.session.get('user_email'),
        'user_role': request.session.get('user_role'),
        'load_scene_id': request.GET.get('load'),
    }
    return render(request, 'Manager/editor/3d_editor.html', context)

@csrf_exempt
def save_scene_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        return JsonResponse({'status': 'success'})
    return JsonResponse({'status': 'error'}, status=400)

@csrf_exempt
@require_http_methods(["POST"])
def save_scene_api(request):
    try:
        data = json.loads(request.body)
        user_id = request.session.get('user_id')
        
        if not user_id:
            return JsonResponse({'error': 'Необходимо авторизоваться'}, status=401)
        
        scene_name = data.get('scene_name', 'Моя сцена')
        scene_type = data.get('scene_type', 'wedding')
        scene_data = data.get('scene_data', [])
        room_data = data.get('room_data', {})

        scene = EventScene.objects.create(
            user_id=user_id,
            scene_name=scene_name,
            scene_type=scene_type,
            scene_data=scene_data,
            room_data=room_data
        )
        
        return JsonResponse({
            'success': True,
            'scene_id': scene.id,
            'message': 'Сцена успешно сохранена!'
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["GET"])
def load_scenes_api(request):
    try:
        user_id = request.session.get('user_id')
        
        if not user_id:
            return JsonResponse({'error': 'Необходимо авторизоваться'}, status=401)
        
        scenes = EventScene.objects.filter(user_id=user_id).order_by('-created_at')
        scenes_list = []
        
        for scene in scenes:
            scenes_list.append({
                'id': scene.id,
                'name': scene.scene_name,
                'type': scene.scene_type,
                'created_at': scene.created_at.strftime('%Y-%m-%d %H:%M'),
                'scene_data': scene.scene_data,
                'room_data': scene.room_data
            })
        
        return JsonResponse({'success': True, 'scenes': scenes_list})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["GET"])
def load_scene_api(request, scene_id):
    try:
        user_id = request.session.get('user_id')
        
        if not user_id:
            return JsonResponse({'error': 'Необходимо авторизоваться'}, status=401)
        
        scene = EventScene.objects.get(id=scene_id, user_id=user_id)
        
        return JsonResponse({
            'success': True,
            'scene': {
                'id': scene.id,
                'name': scene.scene_name,
                'type': scene.scene_type,
                'scene_data': scene.scene_data,
                'room_data': scene.room_data
            }
        })
    except EventScene.DoesNotExist:
        return JsonResponse({'error': 'Сцена не найдена'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@csrf_exempt
@require_http_methods(["DELETE"])
def delete_scene_api(request, scene_id):
    try:
        user_id = request.session.get('user_id')
        
        if not user_id:
            return JsonResponse({'error': 'Необходимо авторизоваться'}, status=401)
        
        scene = EventScene.objects.get(id=scene_id, user_id=user_id)
        scene.delete()
        
        return JsonResponse({'success': True, 'message': 'Сцена удалена'})
    except EventScene.DoesNotExist:
        return JsonResponse({'error': 'Сцена не найдена'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


def my_scenes_view(request):
    context = {
        'user_name': request.session.get('user_name'),
        'user_email': request.session.get('user_email'),
        'user_role': request.session.get('user_role'),
    }
    return render(request, 'Manager/editor/my_scenes.html', context)