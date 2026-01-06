
from django import forms

from config import models
from framarama.base import forms as base


class SettingsForm(base.BaseModelForm):
    class Meta:
        model = models.Settings
        fields = ['name']
        widgets = {
            'name': base.charFieldWidget()
        }


class InternalUserSettingsForm(SettingsForm):
    version_fix = forms.CharField(
        max_length=64, widget=base.charFieldWidget(),
        label='Version', help_text='List of valid versions to use for this user - see PEP-0404')

    class Meta(SettingsForm.Meta):
        entangled_fields = {'properties': ['version_fix']}


class VariablesSettingsForm(base.BaseVariablesModelForm):

    def __init__(self, data=None, instance=None, *args, **kwargs):
        super().__init__(SettingsForm, data, instance, *args, **kwargs);

    def get_vars(self, model):
        return model.properties

    def set_vars(self, model, variables):
        model.properties = variables

