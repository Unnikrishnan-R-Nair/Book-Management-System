from django.shortcuts import render, redirect

from django.views.generic import View

from bookapp.models import Book

from bookapp.forms import BookForm

from django.contrib import messages

# Create your views here.


class BookListView(View):

    def get(self, request, *args, **kwargs):

        data = Book.objects.all()

        return render(request, 'bookapp/book_list.html', {'data': data})


class BookCreateView(View):

    def get(self, request, *args, **kwargs):

        form = BookForm()

        return render(request, 'bookapp/book_add.html', {'form': form})
    
    def post(self, request, *args, **kwargs):

        form = BookForm(request.POST, files=request.FILES)

        if form.is_valid():

            form.save()

            messages.success(request, 'Book added')

            return redirect('book-list')
        
        messages.error(request, 'Book failed to add !!!')
        
        return render(request, 'bookapp/book_add.html', {'form': form})


class BookUpdateView(View):

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        book_obj = Book.objects.get(id=id)

        form = BookForm(instance=book_obj)

        return render(request, 'bookapp/book_edit.html', {'form': form})
    
    def post(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        book_obj = Book.objects.get(id=id)

        form = BookForm(request.POST, files=request.FILES, instance=book_obj)

        if form.is_valid():

            form.save()

            messages.success(request, 'Book details updated.')

            return redirect('book-list')
        
        messages.error(request, 'Book details failed to update !!!')
        
        return render(request, 'bookapp/book_edit.html', {'form': form})
    


class BookDetailView(View):

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        data = Book.objects.get(id=id)

        return render(request, 'bookapp/book_detail.html', {'data': data})
    

class BookDeleteView(View):

    def get(self, request, *args, **kwargs):

        id = kwargs.get('pk')

        Book.objects.get(id=id).delete()

        messages.success(request, 'Book deleted.')

        return redirect('book-list')