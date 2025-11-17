from django.db import models
# Abstractuserクラスをインポート
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    pass