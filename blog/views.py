from django.shortcuts import render , get_object_or_404 ,redirect
from .models import Post , Feedback
from .forms import FeedbackForm

def home(request):
    post = Post.objects.all()
    context = {
        'post': post
    }
    return render(request,'home.html',context)



def post_list(request,slug):
    post = get_object_or_404(Post , slug=slug)
    context = {
        'post': post
    }
    return render(request,'post_list.html',context)

def feedback_form(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            return redirect('home')
    else:
        form = FeedbackForm()
        questions = Feedback.objects.filter(is_active=True).order_by('-created_at')


        context = {
            'form': form,
            'questions': questions
        }
        return render(request,'feedback.html',context)