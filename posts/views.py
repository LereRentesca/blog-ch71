from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.urls import reverse_lazy
from .models import Post
from django.contrib.auth.models import User

# Create your views here.
class PostListView(ListView): # GET Request -> List
    # template_name attribute renders a specific html
    template_name = "postsTemplates/list.html"
    # models attribute let django know from which model (table) we want to retrieve the data
    model = Post
    # context_object_name attribute allow us to change the key name on the context to call it inside the templates
    context_object_name = "posts"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        print(context)
        return context

class PostDetailView(DetailView): # GET Request -> Single object
    template_name = "postsTemplates/detail.html"
    model = Post
    context_object_name = "post"

class PostCreateView(CreateView): # GET Request first -> Display Empty form
                                    # POST Request Second -> Create new obj
    template_name = "postsTemplates/new.html"
    model = Post
    # fields attribute is a list that allow us to enable/disable the inputs to render in the html
    fields = ["title", "subtitle", "body"]

    def form_valid(self, form):
        # This function help us to run some validations before we create the obj
        form.instance.author = User.objects.first() # admin
        return super().form_valid(form)


class PostUpdateView(UpdateView): # GET Request first -> form with existing values
                                    # POST Request second -> Update any attribute
    template_name = "postsTemplates/edit.html"
    model = Post
    fields = ["title", "subtitle","body"]

class PostDeleteView(DeleteView): # GET Request first -> Display a warning form
                                    # POST Request second -> Delete the record and redirect to another url
    template_name = "postsTemplates/delete.html"
    model = Post
    # success_url attribute allow us to redirect the user to another view if the request was successful
    success_url = reverse_lazy("post_list")