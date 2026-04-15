from rest_framework.pagination import PageNumberPagination

class TaskPagination(PageNumberPagination):
    page_size = 10

class NotificationPagination(PageNumberPagination):
    page_size = 5

class ReportPagination(PageNumberPagination):
    page_size = 25