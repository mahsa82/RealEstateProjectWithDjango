from django.urls import path , re_path
from . import views
from .views import AgentProfileView

urlpatterns = [
    path('', views.AgentListView.as_view() , name='agents_list'),
    re_path(r'^(?P<slug>[-\w\u0600-\u06FF]+)/$', AgentProfileView.as_view(), name='agent_profile'),
    re_path(r'^(?P<slug>[-\w\u0600-\u06FF]+)/properties/$', views.agent_property_list, name='agent_property_list'),
]
