from django.db import models

class AgentConversation(models.Model):

    user = models.CharField(max_length=100)

    query = models.TextField()

    response = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user