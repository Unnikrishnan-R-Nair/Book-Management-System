from django import forms

from bookapp.models import Book


class BookForm(forms.ModelForm):

    
    class Meta:

        model = Book

        fields = '__all__'

        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description':forms.Textarea(attrs={'class':'form-control', 'rows': 5}),
            'price':forms.NumberInput(attrs={'class':'form-control'}),
            'author':forms.TextInput(attrs={'class':'form-control'}),
            'genre':forms.Select(attrs={'class':'form-select'}),
            'image':forms.FileInput(attrs={'class':'form-control'}),
        }