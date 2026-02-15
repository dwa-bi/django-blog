from django.db import models

class Post(models.Model):
    title = models.CharField("Заголовок", max_length=200)
    text = models.TextField("Текст")
    created_date = models.DateTimeField("Дата створення", auto_now_add=True)

    def __str__(self):
        return self.title
