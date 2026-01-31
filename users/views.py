from django.shortcuts import render, redirect
from .userform import UserForm
from .models import Profile


def users(request):
    form = UserForm()

    if request.method == "POST":
        form = UserForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')

    return render(request, 'user.html', {'form': form})

def allusers(request):
    data=Profile.objects.all()
    con={"allusers":data}
    return render(request,'allusers.html',con)