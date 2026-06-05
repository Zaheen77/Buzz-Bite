"""BUZZBITE URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/2.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from BUZZBITEAPP import views

urlpatterns = [
    path('',views.loginn),
    path('login_post',views.login_post),
    path('logout',views.logout),
    path('Adminhome', views.Adminhome),
    path('Managerhome', views.Managerhome),
    path('Userhome', views.Userhome),
#-------------------------------

    path('admin_add_menu',views.admin_add_menu),
    path('admin_add_menu_post',views.admin_add_menu_post),
    path('admin_edit_menu/<id>', views.admin_edit_menu),
    path('admin_edit_menu_post/<id>', views.admin_edit_menu_post),
    path('admin_delete_menu/<id>', views.admin_delete_menu),
    path('admin_view_user_list', views.admin_view_user_list),
    path('admin_block_user/<id>', views.admin_block_user) ,
    path('admin_unblock_user/<id>', views.admin_unblock_user),
    path('admin_View_Manager', views.admin_view_manager),
    path('admin_edit_manager/<id>', views.admin_edit_manager),
    path('admin_edit_mananger_post/<id>',views.admin_edit_manager_post),
    path('admin_delete_manager/<id>',views.admin_delete_manager),
    path('admin_view_menu', views.admin_view_menu),
    path('admin_view_review', views.admin_view_review),
#-----------------------------------------------------------------------
    path('Manager_register', views.Manager_register),
    path('Manager_register_post', views.Manager_register_post),
    path('Manager_add_table',views.Manager_add_table),
    path('Manager_add_table_post', views.Manager_add_table_post),
    path('Manager_view_table',views.Manager_view_table),
    path('Manager_update_table/<id>', views.Manager_update_table),
    path('Manager_update_table_post/<id>', views.Manager_update_table_post),
    path('Manager_view_table_reservation_menu/<id>', views.Manager_view_table_reservation_menu),
    path('Manager_view_user/<id>',views.Manager_view_user),
    path('Manager_view_orderhistory',views.Manager_view_orderhistory),
    path('Manager_view_reviewandratings/<id>', views.Manager_view_reviewandratings),
    path('Manager_view_payment', views.Manager_view_payment),
    path('Manager_view_prebooking', views.Manager_view_prebooking),
    path('Manager_Update_prebooking_status/<id>', views.Manager_Update_prebooking_status),
    path('manager_view_menu', views.manager_view_menu),
    path('Manager_view_orderhistory_post', views.Manager_view_orderhistory_post),
    path('Manager_delete_Table/<id>', views.Manager_delete_Table),
#------------------------------------------------------------------------------------------------------------
    path('user_register',views.user_register),
    path('user_register_post',views.user_register_post),
    path('user_view_manager',views.user_view_manager),
    path('user_add_cart/<id>', views.user_add_cart),
    path('user_add_cart_post/<id>', views.user_add_cart_post),
    path('user_view_cart/<id>', views.user_view_cart),
    path('user_delete_cart/<id>', views.user_delete_cart),
    path('canceltable/<id>', views.canceltable),
    path('user_View_table/<id>', views.user_View_table),
    path('user_book_table/<id>', views.user_book_table),
    path('user_View_own_menu/<id>', views.user_View_own_menu),
    path('user_View_others_review_ratings', views.user_View_others_review_ratings),
    path('user_send_review_ratings/<id>', views.user_send_review_ratings),
    path('user_view_prebookingstatus', views.user_view_prebookingstatus),
    path('choose_option', views.choose_option),
    path('place_order_with_prebooking', views.place_order_with_prebooking),
    path('view_booked_table/<id>', views.view_booked_table),
    path('user_send_review_ratings_post/<id>', views.user_send_review_ratings_post),
    path('user_view_table_reserved_manager', views.user_view_table_reserved_manager),
    path('payment_mode/<rid>', views.payment_mode),
    path('payment_mode_post/<rid>', views.payment_mode_post),
    path('on_payment_success/<id>', views.on_payment_success),

]




