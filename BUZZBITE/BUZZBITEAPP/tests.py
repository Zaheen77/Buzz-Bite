from django.test import TestCase

# Create your tests here.
amount = int(i.quantity) * int(i.OWN_MENU.MENU.price)
obj = order()
obj.USER = user.objects.filter(LOGIN = request.session['lid'])
obj.status = "pending"
obj.amount = amount
obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
obj.pre_book_date = selected_date
obj.save()
obj = ordertable()
obj.TABLE_id = 1
obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
obj.quantity = i.quantity
obj.save()
cart.objects.filter(USER__LOGIN=request.session['lid']).delete()