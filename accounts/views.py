from django.contrib.auth.views import (
    LoginView,
    LogoutView
)
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy

# Create your views here.
class CustomLoginView(LoginView):
    template_name = "accountsTemplates/login.html"

class CustomLogoutView(LogoutView):
    template_name = "accountsTemplates/logout.html"

class SignUpView(CreateView):
    template_name = "accountsTemplates/signup.html"
    # form_class attribute allow us to create objects from a form file
    # we use this one when we want to have a custom form
    form_class = UserCreationForm # username, pass1 and pass2
    success_url = reverse_lazy("login")