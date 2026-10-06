from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Book
def book(request):
    if request.method == "POST":
        bn = request.POST.get("book_name")
        bd = request.POST.get("book_description")
        bi = request.FILES.get("book_image")
        Book.objects.create(book_name = bn, book_description = bd, book_image = bi)
        return redirect("/")
    queryset = Book.objects.all()
    context = {'books':queryset}

    return render(request,"books.html",context)

def delete_book(request,id):
    data = Book.objects.get(id=id)
    data.delete()
    return redirect('/')

def update_book(request,id):
    queryset = Book.objects.get(id=id)
    if request.method =="POST":
        bn = request.POST.get('book_name')
        bd = request.POST.get ('book_description')
        bi = request.FILES.get('book_image')
        queryset.book_name = bn
        queryset.book_description = bd
        if bi:
            queryset.book_image = bi
        queryset.save()
        return redirect('/')

    context = {"book" : queryset}
    return render(request,'updatebooks.html',context)

def register_page(request):
    return render(request, 'register.html')

# git init
# git remote add origin <link_of_a_repo>
#git commit -m "Initial commit"
# git branch -m master main
# git push origin main