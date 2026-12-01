from django.views.generic import TemplateView
from django.shortcuts import HttpResponse, render

class HomePageView(TemplateView): # Class Based Views - Inheritance (OOP)
    template_name = "pagesTemplates/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["name"] = "Luis Renteria"
        context["email"] = "lrenteria@sdgku.edu"
        context["address"] = "Something 444, CA"
        return context
    

class AboutPageView(TemplateView): # Assignment 1
    template_name = "pagesTemplates/about.html"


# Function Based Views
def contact_page(request):
    # return HttpResponse("Hello World from a FBV")
    # print(request.__dict__)    

    contact_info = {
        "name": "Luis",
        "address": "Something 444, CA",
        "email": "lrenteria@sdgku.edu"
    }

    return render(request, "pagesTemplates/contact.html", contact_info)
