from django import forms

class SignUpForm(forms.Form):
    full_name = forms.CharField(
        label="Full Name",
        widget=forms.TextInput(attrs={
            "class": "form-control signup-input",
            "placeholder": "ex:- abi"
        })
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            "class": "form-control signup-input",
            "placeholder": "Enter your email"
        })
    )
    mobile = forms.CharField(
        widget=forms.TextInput(attrs={
            "class": "form-control signup-input",
            "placeholder": "Mobile Number"
        })
    )
    class_in_school = forms.ChoiceField(
        choices=[("5","Class 5"),("6","Class 6"),("7","Class 7"),("8","Class 8"),
                 ("9","Class 9"),("10","Class 10"),("11","Class 11"),("12","Class 12")],
        widget=forms.Select(attrs={
            "class": "form-control signup-input"
        })
    )
    preferred_language = forms.ChoiceField(
        choices=[("tamil","Tamil"),("english","English"),("hindi","Hindi")],
        widget=forms.Select(attrs={
            "class": "form-control signup-input"
        })
    )
