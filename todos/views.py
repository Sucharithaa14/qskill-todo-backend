from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Todo
from .serializers import TodoSerializer, TodoUpdateSerializer


# ──────────────────────────────────────────────────────────
# LIST  &  CREATE
# ──────────────────────────────────────────────────────────

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def todo_list_create(request):
    """
    GET  /api/todos/          – list all todos for the logged-in user
    POST /api/todos/          – create a new todo
    """
    if request.method == 'GET':
        # Optional filters: ?completed=true|false  ?priority=low|medium|high
        todos = Todo.objects.filter(user=request.user)

        completed = request.query_params.get('completed')
        if completed is not None:
            todos = todos.filter(is_completed=completed.lower() == 'true')

        priority = request.query_params.get('priority')
        if priority:
            todos = todos.filter(priority=priority.lower())

        serializer = TodoSerializer(todos, many=True)
        return Response({
            'count': todos.count(),
            'todos': serializer.data
        })

    # POST – create
    serializer = TodoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({
            'message': 'Todo created successfully.',
            'todo': serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ──────────────────────────────────────────────────────────
# RETRIEVE  /  UPDATE  /  DELETE
# ──────────────────────────────────────────────────────────

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def todo_detail(request, pk):
    """
    GET    /api/todos/<id>/   – retrieve a single todo
    PUT    /api/todos/<id>/   – full update
    PATCH  /api/todos/<id>/   – partial update
    DELETE /api/todos/<id>/   – delete
    """
    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
    except Todo.DoesNotExist:
        return Response({'error': 'Todo not found.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        return Response(TodoSerializer(todo).data)

    if request.method in ('PUT', 'PATCH'):
        partial = request.method == 'PATCH'
        serializer = TodoSerializer(todo, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Todo updated successfully.',
                'todo': serializer.data
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE
    todo.delete()
    return Response({'message': 'Todo deleted successfully.'}, status=status.HTTP_200_OK)


# ──────────────────────────────────────────────────────────
# MARK AS COMPLETE / INCOMPLETE
# ──────────────────────────────────────────────────────────

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def todo_mark_complete(request, pk):
    """
    PATCH /api/todos/<id>/complete/  – toggle is_completed = True
    """
    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
    except Todo.DoesNotExist:
        return Response({'error': 'Todo not found.'}, status=status.HTTP_404_NOT_FOUND)

    todo.is_completed = True
    todo.save()
    return Response({
        'message': f'"{todo.title}" marked as completed.',
        'todo': TodoSerializer(todo).data
    })


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def todo_mark_incomplete(request, pk):
    """
    PATCH /api/todos/<id>/incomplete/  – toggle is_completed = False
    """
    try:
        todo = Todo.objects.get(pk=pk, user=request.user)
    except Todo.DoesNotExist:
        return Response({'error': 'Todo not found.'}, status=status.HTTP_404_NOT_FOUND)

    todo.is_completed = False
    todo.save()
    return Response({
        'message': f'"{todo.title}" marked as incomplete.',
        'todo': TodoSerializer(todo).data
    })


# ──────────────────────────────────────────────────────────
# BULK DELETE COMPLETED
# ──────────────────────────────────────────────────────────

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def todo_clear_completed(request):
    """
    DELETE /api/todos/clear-completed/  – delete all completed todos
    """
    deleted_count, _ = Todo.objects.filter(user=request.user, is_completed=True).delete()
    return Response({
        'message': f'{deleted_count} completed todo(s) deleted.'
    })
