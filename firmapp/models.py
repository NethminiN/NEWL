from django.db import models

class Member(models.Model):
    name = models.CharField(max_length=100, unique=True)
    cpm = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return f"{self.name} ({self.cpm})"

class Investment(models.Model):
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='investment')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)  # system date auto-recorded

    def __str__(self):
        return f"{self.member.name} invested {self.amount} on {self.created_at.date()}"
