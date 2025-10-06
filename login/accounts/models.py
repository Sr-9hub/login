from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser, PermissionsMixin, BaseUserManager
)
from django.core.validators import RegexValidator

phone_validator = RegexValidator(
    regex=r'^\d{11}$',
    message='Phone number must be 11 digits.'
)

national_code_validator = RegexValidator(
    regex=r'^\d{10}$',
    message='National code must be 10 digits.'
)

class UserManager(BaseUserManager):
    def create_user(self, phone, national_code, name=None, password=None, **extra_fields):
        if not phone:
            raise ValueError("Users must have a phone number")
        if not national_code:
            raise ValueError("Users must have a national_code")
        phone = str(phone)
        user = self.model(phone=phone, national_code=national_code, name=name, **extra_fields)
        if password:
            user.set_password(password)
        else:
            user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, national_code, name=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if not password:
            raise ValueError("Superuser must have a password.")
        return self.create_user(phone=phone, national_code=national_code, name=name, password=password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    name = models.CharField(max_length=150, blank=True, null=True)
    phone = models.CharField(max_length=11, unique=True, validators=[phone_validator])
    national_code = models.CharField(max_length=10, unique=True, validators=[national_code_validator])
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['national_code']

    def __str__(self):
        return f"{self.phone} ({self.name or 'No name'})"
