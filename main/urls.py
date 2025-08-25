from django.urls import path
from.views import *
urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('post/create/',create_post, name='create_post')

]