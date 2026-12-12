from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    FormView,
    View
)
from django.urls import reverse_lazy, reverse
from .models import Post, Status
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic.detail import SingleObjectMixin

# Create your views here.
class PostListView(ListView): # GET Request -> List
    # template_name attribute renders a specific html
    template_name = "postsTemplates/list.html"
    # models attribute let django know from which model (table) we want to retrieve the data
    model = Post
    # context_object_name attribute allow us to change the variable name on how we call it inside of the template
    context_object_name = "posts"
    
    def get_queryset(self):
        status = Status.objects.get(name="Published")
        return Post.objects.filter(status=status).order_by("created_on")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "Published"
        return context

    
class PostArchivedListView(ListView):
    template_name = "postsTemplates/list.html"
    model = Post
    context_object_name = "posts"
    def get_queryset(self):
        status = Status.objects.get(name="Archived")
        return Post.objects.filter(status=status, author=self.request.user).order_by("created_on")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "My Archived Posts"
        return context

class PostDraftListView(ListView):
    template_name = "postsTemplates/list.html"
    model = Post
    context_object_name = "posts"
    def get_queryset(self):
        status = Status.objects.get(name="Draft")
        return Post.objects.filter(status=status, author=self.request.user).order_by("created_on")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["status"] = "My Drafts Posts"
        return context

class PostDetailView(LoginRequiredMixin, DetailView): # GET Request -> Single object
    template_name = "postsTemplates/detail.html"
    model = Post
    context_object_name = "post"
    
# ----------------------------------------------------

class PostCreateView(LoginRequiredMixin, CreateView): # GET Request first -> Display Empty Form
                                  # POST Request second -> Create new obj
    template_name = "postsTemplates/new.html"
    model = Post
    # fields attribute is a list that allow us to enable/disable the inputs to render in the html
    fields = ["title", "subtitle", "body", "status"]

    def form_valid(self, form):
        # This function help us to run some validations before we create the obj
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView): # GET Request first -> form with existing values
                                  # POST Request second -> update any attribute
    template_name = "postsTemplates/edit.html"
    model = Post
    fields = ["title", "subtitle", "body", "status"]

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        else: 
            return False
        

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView): # GET Request first -> Display a warning form
                                  # POST Request second -> Delete the record and redirect to other url
    template_name = "postsTemplates/delete.html"
    model = Post
    # success_url attribute allow us to redirect the user to another view if the request was successful
    success_url = reverse_lazy("post_list")

    def test_func(self):
        post = self.get_object()
        if self.request.user == post.author:
            return True
        else: 
            return False
