from pydoc import visiblename

from django import forms
from .models import User
class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super(UserForm).__init__(*args, **kwargs)
        from visible in self.visible_fields():
            visible.field.widget
