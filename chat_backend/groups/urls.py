from django.urls import path
from . import views

urlpatterns = [
    # 群组管理
    path('groups/create/', views.create_group, name='create_group'),
    path('groups/my/', views.my_groups, name='my_groups'),
    path('groups/<uuid:group_id>/', views.group_detail, name='group_detail'),
    path('groups/<uuid:group_id>/update/', views.update_group, name='update_group'),
    path('groups/<uuid:group_id>/disband/', views.disband_group, name='disband_group'),

    # 成员管理
    path('groups/<uuid:group_id>/members/add/', views.add_member, name='add_member'),
    path('groups/<uuid:group_id>/members/<uuid:user_id>/remove/', views.remove_member, name='remove_member'),
    path('groups/<uuid:group_id>/members/<uuid:user_id>/role/', views.update_member_role, name='update_member_role'),
    path('groups/<uuid:group_id>/leave/', views.leave_group, name='leave_group'),
]