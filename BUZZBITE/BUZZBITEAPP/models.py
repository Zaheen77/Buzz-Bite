from django.db import models

# Create your models here.
class login(models.Model):
    username=models.CharField(max_length=200)
    password=models.CharField(max_length=200)
    usertype=models.CharField(max_length=200)

class menu(models.Model):
    name=models.CharField(max_length=200)
    price=models.CharField(max_length=200)
    discription=models.CharField(max_length=200)
    image=models.CharField(max_length=200)

class user(models.Model):

    name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    ph_no=models.CharField(max_length=200)
    pin=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    LOGIN=models.ForeignKey(login, default=1,on_delete=models.CASCADE)

class manager(models.Model):
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    ph_no=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    landmark=models.CharField(max_length=200)
    LOGIN=models.ForeignKey(login, default=1,on_delete=models.CASCADE)

class table(models.Model):
    tablenumber=models.CharField(max_length=200)
    count=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    MANAGER=models.ForeignKey(manager, default=1,on_delete=models.CASCADE)



class tablereservation(models.Model):
    TABLE=models.ForeignKey(table, default=1,on_delete=models.CASCADE)
    USER=models.ForeignKey(user, default=1,on_delete=models.CASCADE)
    date=models.CharField(max_length=200)

class orderr(models.Model):
    USER = models.ForeignKey(user, default=1, on_delete=models.CASCADE)
    status = models.CharField(max_length=200)
    date = models.CharField(max_length=200)
    amount = models.CharField(max_length=200)
    pre_book_date = models.CharField(max_length=200,default="pending")
    MANAGER = models.ForeignKey(manager, default=1, on_delete=models.CASCADE)



class ordertable(models.Model):
    ORDER = models.ForeignKey(orderr, default=1, on_delete=models.CASCADE)
    TABLE = models.ForeignKey(table, default=1, on_delete=models.CASCADE)

class order_table_menu(models.Model):
    MENU=models.ForeignKey(menu, default=1,on_delete=models.CASCADE)
    ORDER_TABLE = models.ForeignKey(ordertable, default=1, on_delete=models.CASCADE)
    quantity=models.CharField(max_length=200)

class cart(models.Model):
    TABLE_RESERVATION=models.ForeignKey(tablereservation, default=1,on_delete=models.CASCADE)
    MENU=models.ForeignKey(menu, default=1,on_delete=models.CASCADE)
    quantity=models.CharField(max_length=200)

class reviewsandratings(models.Model):
    USER = models.ForeignKey(user, default=1,on_delete=models.CASCADE)
    ORDER = models.ForeignKey(orderr, default=1, on_delete=models.CASCADE)
    reviews=models.CharField(max_length=200)
    ratings=models.CharField(max_length=200)
    date=models.CharField(max_length=200)

class payment(models.Model):
    USER=models.ForeignKey(user, default=1,on_delete=models.CASCADE)
    ORDER = models.ForeignKey(orderr, default=1, on_delete=models.CASCADE)
    payment_status=models.CharField(max_length=200)
    payment_date=models.CharField(max_length=200)
    amount = models.CharField(max_length=200)



