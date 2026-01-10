import logging

from django import forms

from config.models import Finishing
from config.plugins import FinishingPluginImplementation
from config.forms.frame import FinishingForm

from framarama.base import forms as base


logger = logging.getLogger(__name__)


class GroupForm(FinishingForm):
    name = forms.CharField(label='Name', required=False, help_text='Name of group (used for variable prefix)', widget=base.charFieldWidget())

    dependencies = {}

    class Meta(FinishingForm.Meta):
        untangled_fields = [_f for _f in FinishingForm.Meta.untangled_fields if _f not in ['image_in', 'image_out']]
        entangled_fields = {'plugin_config': ['name']}

    field_order = Meta.untangled_fields + Meta.entangled_fields['plugin_config']


class VariablesGroupForm(base.BaseVariablesModelForm):

    def __init__(self, data=None, instance=None, *args, **kwargs):
        super().__init__(GroupForm, data, instance, *args, **kwargs)

    def get_vars(self, model):
        return model.plugin_config.get('variables', {})

    def set_vars(self, model, variables):
        model.plugin_config['variables'] = variables


class Implementation(FinishingPluginImplementation):
    CAT = Finishing.CAT_GROUP
    TITLE = 'Group'
    DESCR = 'Group elements and provide optional variables'
    
    Form = VariablesGroupForm

    def enter(self, model, config, ctx):
        if 'variables' in config:
            ctx.push_variables(config['name'], config['variables'])

    def leave(self, model, config, ctx):
        if 'variables' in config:
            ctx.pop_variables(config['name'])
    
    def run(self, model, config, image, ctx):
        return image

