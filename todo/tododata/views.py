import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404
from .models import Todo


@csrf_exempt
def todos_collection(request):
    if request.method == 'GET':
        items = list(Todo.objects.values('id', 'title', 'completed').order_by('id'))
        return JsonResponse(items, safe=False)

    if request.method == 'POST':
        data = {}
        if request.body:
            try:
                data = json.loads(request.body.decode('utf-8'))
            except Exception:
                return JsonResponse({'error': 'Invalid JSON'}, status=400)
        title = (data.get('title') or 'New Task').strip()
        completed = bool(data.get('completed', False))
        todo = Todo.objects.create(title=title, completed=completed)
        return JsonResponse({'id': todo.id, 'title': todo.title, 'completed': todo.completed}, status=201)

    return HttpResponseNotAllowed(['GET', 'POST'])


@csrf_exempt
def todo_detail(request, todo_id):
    # For DELETE, make it idempotent: don't 404 if it doesn't exist
    if request.method == 'DELETE':
        Todo.objects.filter(pk=todo_id).delete()
        return JsonResponse({}, status=204)

    todo = get_object_or_404(Todo, pk=todo_id)

    if request.method == 'GET':
        return JsonResponse({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

    if request.method == 'PUT':
        
        if request.body:
            try:
                data = json.loads(request.body.decode('utf-8'))
            except Exception:
                return JsonResponse({'error': 'Invalid JSON'}, status=400)
        if 'title' in data:
            todo.title = str(data['title'])
        if 'completed' in data:
            todo.completed = bool(data['completed'])
        todo.save()
        return JsonResponse({'id': todo.id, 'title': todo.title, 'completed': todo.completed})

    # Fallback: respond OK with empty body for any other method (kept simple per request)
    return JsonResponse({})