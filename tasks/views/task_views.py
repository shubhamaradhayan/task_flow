from tasks.models.task_models import Task
from tasks.serializers.TaskSerializer import TaskSerializer
from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from task_flow.pagination import *
from rest_framework.generics import ListAPIView
import logging
logger = logging.getLogger(__name__)
class TaskList(APIView):
# class TaskList(ListAPIView):

    permission_classes = [IsAuthenticated]
    # pagination_class = TaskPagination

    """
    List all tasks, or create a new task.
    """

    cache_key_version = 1

    def get(self, request):  
        
        status_param = request.GET.get('status')

        if status_param:
            status_param = status_param.lower()
        try:
            page = int(request.GET.get('page', 1))
        except ValueError:
            page = 1

        
        if page < 1 : page = 1

        cache_key = f"tasks_v{self.cache_key_version}_{request.user.id}_page_{page}_status_{status_param}"
        cached = cache.get(cache_key)

        if cached :
            return Response(cached)
        page_size = 10
        VALID_STATUS = ["pending", "completed"]
        tasks = Task.objects.filter(user=request.user).select_related("user").order_by("-created_at")
        if status_param in VALID_STATUS :
            tasks = tasks.filter(status=status_param)

        total = tasks.count()
        start = (page-1)*page_size
        end = page*page_size
        tasks = tasks[start:end]
        
        serializer = TaskSerializer(tasks, many=True)

        response_data = {
            "page": page,
            "page_size": page_size,
            "total": total,
            "results": serializer.data
        }
        cache.set(cache_key, response_data, timeout=60*5)
        return Response(response_data)

    def post(self, request):
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            task = serializer.save(user=request.user)
            logger.info(f"Task created: {task.id} by user {request.user.id}")
            
            cache.delete_pattern(f"tasks_v{self.cache_key_version}_{request.user.id}_*")
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        logger.warning(f"Invalid data: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # path("tasks/<int:id>", TaskList.as_view() , name="taskList"),
    def get_object(self, id, user):
        return get_object_or_404(Task, id=id, user=user)
        # try:
        #     return Task.objects.get(id=id, user=user)
        # except Task.DoesNotExist:
        #     raise Http404
        
    def put(self, request, id):
        task = self.get_object(id, request.user)
        serializer = TaskSerializer(task, data=request.data, partial=True)
        if serializer.is_valid():
            task = serializer.save(user=request.user)
            logger.info(f"Task updated: {task.id} by user {request.user.id}")
            
            cache.delete_pattern(f"tasks_v{self.cache_key_version}_{request.user.id}_*")
            return Response(serializer.data)
        logger.warning(f"Invalid data: {serializer.errors}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def delete(self, request, id):
        task = self.get_object(id, request.user)
        task.delete()
        
        cache.delete_pattern(f"tasks_v{self.cache_key_version}_{request.user.id}_*")
        logger.info(f"Task deleted: {task.id} by user {request.user.id}")
        return Response(status=status.HTTP_204_NO_CONTENT)
