from rest_framework.pagination import PageNumberPagination

class HotelPagination(PageNumberPagination):
    page_size = 2


class RoomPagination(PageNumberPagination):
    page_size = 2
