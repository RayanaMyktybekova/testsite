from rest_framework.pagination import PageNumberPagination


class CategoryLargeResultsSetPagination(PageNumberPagination):
    page_size = 8


class ProductLargeResultsSetPagination(PageNumberPagination):
    page_size = 5