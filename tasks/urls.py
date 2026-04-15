from django.urls import path

from tasks.views.task_views import TaskList
from django.urls import path


urlpatterns = [
    path("tasks/", TaskList.as_view() , name="taskList"),
    path("tasks/<int:id>", TaskList.as_view() , name="task"),
]