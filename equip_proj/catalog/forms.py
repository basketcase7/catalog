from django import forms
from .models import Equipment, PassportFile

class EquipmentForm(forms.ModelForm):
    attributes_json = forms.CharField(widget=forms.HiddenInput(), required=False)

    class Meta:
        model = Equipment
        fields = ["name", "type", "site", "workshop", "serial_number"]

    def clean(self):
        cleaned = super().clean()
        attrs_json = cleaned.get("attributes_json") or "{}"
        try:
            import json
            attrs = json.loads(attrs_json)
            if not isinstance(attrs, dict):
                raise forms.ValidationError("Некорректные характеристики.")
            cleaned["attributes"] = attrs
        except Exception:
            raise forms.ValidationError("Некорректный формат характеристик.")
        return cleaned

    def save(self, commit=True):
        obj = super().save(commit=False)
        obj.attributes = self.cleaned_data.get("attributes", {})
        if commit:
            obj.save()
        return obj

class PassportForm(forms.ModelForm):
    class Meta:
        model = PassportFile
        fields = ["file"]
