from django.urls import path
from .views import shadow_sentence

urlpatterns = [
    path('', shadow_sentence, name='shadow_sentence'),
]
