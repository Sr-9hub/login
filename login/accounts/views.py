from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import User
from .serializers import UserCreateSerializer, UserListSerializer

#for api
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]

    def get_serializer_class(self):
        if self.action == "create":
            return UserCreateSerializer
        return UserListSerializer




# for html
def auth_check_view(request):
    if request.method == "POST":
        phone = request.POST.get("phone")
        national_code = request.POST.get("national_code")
        password = request.POST.get("password")

        try:
            user = User.objects.get(phone=phone, national_code=national_code)
            if user.check_password(password):
                users = User.objects.all()
                return render(request, "auth_check.html", {"users": users, "success": True})
        except User.DoesNotExist:
            pass

        return render(request, "auth_check.html", {"error": "اطلاعات وارد شده اشتباه است"})

    return render(request, "auth_check.html")
