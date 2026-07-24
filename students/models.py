from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import AbstractUser


class Student(AbstractUser):
    student_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    enrollment_date = models.DateField()
    gpa = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    avatar = models.ImageField(upload_to='students/avatars/', blank=True, null=True)
    website = models.URLField(blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'student_id'
    REQUIRED_FIELDS = ['username', 'email']

    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name='groups',
        blank=True,
        help_text='The groups this user belongs to.',
        related_name='student_set',
        related_query_name='student',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name='user permissions',
        blank=True,
        help_text='Specific permissions for this user.',
        related_name='student_set',
        related_query_name='student',
    )

    class Meta:
        db_table = 'students_student'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.username}-{self.student_id}")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.student_id})"