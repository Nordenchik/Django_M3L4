import Django_M3L4.django_setup as django_setup
from Django_M3L4.lesson import models
from Django_M3L4.lesson.models import *

some_user = models.User(username = 'user_1', email = 'email@gmail.com', role = 'admin')
some_user.save()