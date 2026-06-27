from django.urls import path
from . import views
urlpatterns=[
    path("get_current_path",views.get_current_path,name="current path info-users"),
    path("get_time_now",views.get_time_now,name='time now-users'),
    path("about",views.about,name="about-users"),
    path("htmlrender",views.hello_html_view,name="hello html view users"),
    path("hellofromusers",views.hellofromusers,name="hello from users"),
    path("getallusers",views.getallusers,name="getallusers"),
    path("redirect_to_getallusers",views.redirectallusers,name="redirect to all of users"),
    path("post_user",views.post_user,name="post_user"),
    path("submit_user",views.submit_user,name="submit_user"),
    path("submit_user_django",views.submit_user_django,name="submit_user_django"),
    path("users_view",views.users_view,name="users_view")
]