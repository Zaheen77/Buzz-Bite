import datetime
import random
import smtplib
import string
from email.mime.text import MIMEText

from django.core.files.storage import FileSystemStorage
from django.db.models import Q, Sum
from django.http import HttpResponse
from django.shortcuts import render, redirect

# Create your views here.
from BUZZBITEAPP.models import *

buzzbite_email = "projectzahl3@gmail.com"
buzzbite_password = "gjoy gcgj sqse edvn"

#--------------------------------------------------------


def loginn(request):
    return render(request,"login_index.html")

def login_post(request):
    username = request.POST['textfield']
    password = request.POST['textfield2']
    data = login.objects.filter(username=username,password=password)
    if data.exists():
        l = data[0]
        request.session['head'] = ""
        request.session['lid'] = l.id
        request.session['lin'] = 1
        if l.usertype=='admin':
            return HttpResponse("<script>alert('Login success');window.location='/Adminhome'</script>")
        if l.usertype == 'manager':
            return HttpResponse("<script>alert('Login success');window.location='/Managerhome'</script>")
        if l.usertype == 'user':
            return HttpResponse("<script>alert('Login success');window.location='/Userhome'</script>")
        else:
            return HttpResponse("<script>alert('Invalid user');window.location='/'</script>")

    else:
        return HttpResponse("<script>alert('User not found');window.location='/'</script>")


def Adminhome(request):
    return render(request,"Admin/index.html")


def Managerhome(request):
    return render(request,"Manager/index.html")

def Userhome(request):
    return render(request,"user/index.html")

def logout(request):
    request.session['lin'] = 0
    return HttpResponse("<script>alert('Logout Success');window.location='/'</script>")

#-----------------------------------------------------



def admin_add_menu(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Add Menu"
    return render(request,"Admin/Add_Menu.html")

def admin_add_menu_post(request):
    name1 = request.POST['textfield']
    price1 = request.POST['textfield2']
    discription1 = request.POST['textarea']
    Image1 = request.FILES['fileField']
    d = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')#
    fs = FileSystemStorage()
    fs.save(r"C:\Users\user\Desktop\BUZZBITE\BUZZBITE\BUZZBITEAPP\static\\"+ d +'.jpg',Image1)
    path = '/static/'+ d +'.jpg'
    data = menu.objects.filter(name=name1,image=path)
    if data.exists():
        return HttpResponse("<script>alert('Menu already added');window.location='/admin_add_menu#book-a-table'</script>")
    else:

        obj = menu()
        obj.name = name1
        obj.price = price1
        obj.discription = discription1
        obj.image = path
        obj.save()

        return HttpResponse("<script>alert('Menu added');window.location='/admin_add_menu#book-a-table'</script>")

def admin_view_menu(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Menu"
    data = menu.objects.all()
    return render(request,"Admin/View_menu.html",{'data':data})

def admin_edit_menu(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Edit Menu"
    data = menu.objects.get(id=id)
    return render(request,"Admin/Edit_Menu.html",{'data':data})

def admin_edit_menu_post(request,id):
    name1 = request.POST['textfield']
    price1 = request.POST['textfield2']
    discription1 = request.POST['textarea']

    if 'fileField' in request.FILES:
        Image1 = request.FILES['fileField']
        d = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        fs = FileSystemStorage()
        fs.save(r"C:\Users\user\Desktop\BUZZBITE\BUZZBITE\BUZZBITEAPP\static\\" + d + '.jpg', Image1)
        path = '/static/' + d + '.jpg'

        menu.objects.filter(id = id).update(name = name1,price = price1,discription = discription1,image = path)
        return HttpResponse("<script>alert('Menu updated');window.location='/admin_view_menu#book-a-table'</script>")
    else:
        menu.objects.filter(id=id).update(name=name1, price=price1, discription=discription1)
        return HttpResponse("<script>alert('Menu updated');window.location='/admin_view_menu#book-a-table'</script>")

def admin_delete_menu(request,id):
    menu.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/'</script>")

def Manager_register(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Add Manager"
    return render(request, "admin/add_manager.html")

def generate_password(pattern="Aa0!Aa0"):
    char_types = {
        'A': string.ascii_uppercase,
        'a': string.ascii_lowercase,
        '0': string.digits,
        '!': "!@#$%^&*()",
    }
    password = ''.join(random.choice(char_types[char]) for char in pattern)
    return password

def Manager_register_post(request):
    request.session['head'] = "Add Managers"
    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    ph_no = request.POST['textfield3']
    place = request.POST['textfield4']
    Landmark = request.POST['textfield5']
    data = login.objects.filter(username=Email)
    if data.exists():
        return HttpResponse("<script>alert('Manager is already Registered');window.location='/Manager_register#book-a-table'</script>")
    else:

        psw = generate_password("Aa0!Aa0")
        obj1 = login()
        obj1.username = Email
        obj1.password = psw
        obj1.usertype = "manager"
        obj1.save()

        obj = manager()
        obj.name = Name
        obj.email = Email
        obj.ph_no = ph_no
        obj.place = place
        obj.landmark = Landmark
        obj.LOGIN = obj1
        obj.save()

        try:
            gmail = smtplib.SMTP('smtp.gmail.com', 587)
            gmail.ehlo()
            gmail.starttls()
            gmail.login(buzzbite_email, buzzbite_password)
        except Exception as e:
            print("Couldn't setup email!!" + str(e))
        msg = MIMEText("verification!!!")
        msg['Subject'] = 'For Login, Your  Password for username ' + str(Email) + 'is ' + psw
        msg['To'] = Email
        msg['From'] = buzzbite_email
        try:
            gmail.send_message(msg)
        except Exception as e:
            print("COULDN'T SEND EMAIL", str(e))
        return HttpResponse("<script>alert('Registration Success');window.location='/Manager_register#book-a-table'</script>")


def admin_view_manager(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Managers"
    data = manager.objects.all()
    return render(request,"admin/View Manager.html", {'data': data})

def admin_edit_manager(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Edit Managers"
    data = manager.objects.get(id=id)
    return render(request,"Admin/Edit manager.html",{'data':data})

def admin_edit_manager_post(request,id):
    Name1 = request.POST['textfield']
    Email1 = request.POST['textfield3']
    ph_no1 = request.POST['textfield3']
    place1 = request.POST['textfield4']
    Landmark1 = request.POST['textfield5']
    manager.objects.filter(id=id).update(name=Name1,email=Email1,ph_no=ph_no1,place=place1,landmark=Landmark1)
    return HttpResponse("<script>alert('Edited');window.location='/admin_View_Manager#book-a-table'</script>")

def admin_delete_manager(request,id):
    manager.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/admin_View_Manager#book-a-table'</script>")




def admin_view_user_list(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Users"
    data =user.objects.all()
    return render(request, "Admin/View user list.html", {'data': data})

def admin_block_user(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    login.objects.filter(id = id).update(usertype = 'blocked')
    return HttpResponse("<script>alert('Blocked');window.location='/admin_view_user_list#book-a-table'</script>")

def admin_unblock_user(request, id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    login.objects.filter(id=id).update(usertype='user')
    return HttpResponse("<script>alert('Unblocked');window.location='/admin_view_user_list#book-a-table'</script>")


def admin_view_review(request):
    request.session['head'] = "Reviews and Ratings"
    data = reviewsandratings.objects.all()
    return render(request,"Admin/View ratings&review.html", {'data': data})


#---------------------------------



def Manager_add_table(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Add Table"
    return render(request,"Manager/add_table.html")

def Manager_add_table_post(request):
    Table_number = request.POST['textfield']
    count = request.POST['textfield2']

    data = table.objects.filter(tablenumber = Table_number)
    if data.exists():
        return HttpResponse("<script>alert('Already Added');window.location='/Manager_add_table#book-a-table'</script>")
    else:
        obj = table()
        obj.tablenumber = Table_number
        obj.count = count
        obj.status = "available"
        obj.MANAGER = manager.objects.get(LOGIN = request.session['lid'])
        obj.save()
        return HttpResponse("<script>alert('Success');window.location='/Manager_view_table#book-a-table'</script>")



def Manager_view_table(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Table"
    data = table.objects.filter(MANAGER__LOGIN=request.session['lid'])
    return render(request, "Manager/view_table.html", {'data': data})

def Manager_update_table(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Update Table"
    data = table.objects.get(id=id)
    return render(request, "Manager/Update_table.html", {'data': data})

def Manager_update_table_post(request,id):
    table_number = request.POST['textfield']
    count = request.POST['textfield2']
    table.objects.filter(id=id).update(tablenumber=table_number,count=count)
    return HttpResponse("<script>alert('Updated');window.location='/Manager_view_table#book-a-table'</script>")

def Manager_delete_Table(request,id):
    table.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/Manager_view_table#book-a-table'</script>")

def Manager_view_table_reservation_menu(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Table Reservation"
    data = tablereservation.objects.filter(TABLE_id = id)
    return render(request,"Manager/View_table_reservation&Menu.html", {'data': data})

def manager_view_menu(request):
    data = menu.objects.all()
    return render(request,"Manager/View_menu.html",{"data":data})

def Manager_view_user(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Table Reserved Users"
    data = user.objects.filter(id=id)
    return render(request, "Manager/View_users.html", {'data': data})

def Manager_view_orderhistory(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Order History"
    return render(request, "Manager/View_order_history.html")

def Manager_view_orderhistory_post(request):
    month = request.POST['select']
    year = request.POST['select2']

    month_mapping = {
        "January": "01", "Februvary": "02", "March": "03", "April": "04",
        "May": "05", "June": "06", "July": "07", "August": "08",
        "september": "09", "october": "10", "november": "11", "december": "12"
    }

    month_number = month_mapping.get(month, "00")
    formatted_date = f"{year}-{month_number}"
    res = ordertable.objects.filter(ORDER__date__startswith=formatted_date,ORDER__MANAGER__LOGIN=request.session['lid']).aggregate(
        total_amount=Sum('ORDER__amount'))
    data = [{
        "total_amount": res.get('total_amount') or 0
    }]
    return render(request,"Manager/View_order_history.html",{"data":data})

def Manager_view_reviewandratings(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Rating"
    data = reviewsandratings.objects.filter(ORDER_id = id)
    return render(request,"Manager/View_reviews_and_ratings.html", {'data': data})

def Manager_view_payment(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Payment"
    data = payment.objects.filter(ORDER__MANAGER__LOGIN=request.session['lid'])
    return render(request,"Manager/View_payment.html", {'data': data})

def Manager_view_prebooking(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View PreBooking"
    data = orderr.objects.filter(MANAGER__LOGIN=request.session['lid'],status='pending')
    print("dataaa",data)
    return render(request,"Manager/View_pre_booking.html", {'data': data})

def Manager_Update_prebooking_status(request,id):
    orderr.objects.filter(id=id).update(status="accepted")
    return HttpResponse("<script>alert('Updated');window.location='/Manager_view_prebooking#book-a-table'</script>")





#-------------------------



def user_register(request):
    return render(request, "user/User_register.html")

def user_register_post(request):
    Name1 = request.POST['textfield']
    Email1 = request.POST['textfield2']
    Ph_no1 = request.POST['textfield3']
    Pin1 = request.POST['textfield4']
    Post1 = request.POST['textfield5']
    Place1 = request.POST['textfield7']
    Password1 = request.POST['textfield6']
    ConfirmPassword1 =  request.POST['textfield8']

    if Password1 == ConfirmPassword1:
        obj1 = login()
        obj1.username = Name1
        obj1.password = Password1
        obj1.usertype = 'user'
        obj1.save()



        obj = user()
        obj.name = Name1
        obj.email = Email1
        obj.ph_no = Ph_no1
        obj.pin = Pin1
        obj.post = Post1
        obj.place = Place1
        obj.LOGIN = obj1

        obj.save()
        return HttpResponse("<script>alert('Registered');window.location='/'</script>")
    else:
        return HttpResponse("<script>alert('Password doesnt match');window.location='/'</script>")


def user_view_manager(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Manager"
    data = manager.objects.all()

    return render(request, "user/View_manager.html", {'data':data})

def user_view_table_reserved_manager(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Table Reseved Manager"
    data = manager.objects.filter(
        table__tablereservation__isnull=False
    ).distinct()
    return render(request,"user/view_table_reserved_managers.html",{"data":data})

def user_View_table(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Table"
    data = table.objects.filter(MANAGER_id=id)
    return render(request,"user/View_table.html", {'data':data})

def user_book_table(request,id):
    obj = tablereservation()
    obj.TABLE_id = id

    obj.USER = user.objects.get(LOGIN=request.session['lid'])
    obj.date = datetime.datetime.now().strftime("%Y-%m-%d")

    obj.save()
    table.objects.filter(id=id).update(status='booked')

    return HttpResponse("<script>alert('Table booked');window.location='/user_view_table_reserved_manager#book-a-table'</script>")

def view_booked_table(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Booked Table"
    data = tablereservation.objects.filter(USER__LOGIN=request.session['lid'],TABLE__MANAGER_id=id)
    print("dataaa",data)
    return render(request,"user/view_booked_table.html",{"data":data})


def user_View_own_menu(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Menu"
    data = menu.objects.all()
    request.session['tablecart'] = id
    return render(request,"user/View_menu.html",{'data':data})


def user_add_cart(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Add To Cart"
    return render(request,"user/Add_to_Cart.html",{"id":id})

def user_add_cart_post(request,id):

    quantity1 = request.POST['textfield']
    obj = cart()
    obj.OWN_MENU_id = id
    obj.USER = user.objects.get(LOGIN=request.session['lid'])
    obj.quantity = quantity1
    obj.TABLE_RESERVATION_id = request.session['tablecart']
    obj.save()
    tid = request.session['tablecart']
    return HttpResponse("<script>alert('added to cart');window.location='/user_view_table_reserved_manager#book-a-table'</script>")

def user_view_cart(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Cart"
    data = cart.objects.filter(TABLE_RESERVATION=id)
    return render(request,"user/View_Cart.html",  {'data':data})

def user_delete_cart(request,id):
    cart.objects.get(id=id).delete()
    tid = request.session['tablecart']
    return HttpResponse("<script>alert('Deleted');window.location='/user_view_cart/"+str(tid)+"'</script>")

def canceltable(request,id):
    tablereservation.objects.get(id=id).delete()
    return HttpResponse("<script>alert('Deleted');window.location='/view_booked_table#book-a-table'</script>")

def choose_option(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Choose Option"
    return render(request,"user/choose your option.html",{"d":str(datetime.datetime.now().date())})

def place_order_with_prebooking(request):
    data = tablereservation.objects.filter(USER__LOGIN=request.session['lid'])
    selected_date = request.POST['textfield']
    manager_data = []

    for i in data:
        if i.TABLE.MANAGER.id not in manager_data:
            manager_data.append(i.TABLE.MANAGER.id)

    for i in manager_data:
        obj = orderr()
        obj.USER = user.objects.get(LOGIN=request.session['lid'])
        print(i)
        obj.MANAGER_id = i
        obj.status = "pending"
        obj.amount = 0
        obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
        obj.pre_book_date = selected_date
        obj.save()
        tabledata = tablereservation.objects.filter(TABLE__MANAGER_id=i)
        total_amount = 0

        for j in tabledata:
            obj1 = ordertable()
            obj1.TABLE_id = j.TABLE.id
            obj1.ORDER_id = obj.id
            obj1.save()

            print("Order table created:", obj1)

            cartdata = cart.objects.filter(TABLE_RESERVATION=j)
            for k in cartdata:
                obj2 = order_table_menu()
                obj2.ORDER_TABLE_id = j.TABLE.id
                obj2.MENU = k.MENU
                obj2.quantity = k.quantity
                obj2.save()

                print("Order table menu created:", obj2)

                menu_price = float(k.MENU.price)
                quantity = int(k.quantity)
                total_amount += menu_price * quantity
        orderr.objects.filter(id=obj.id).update(amount=total_amount)

        payment_obj = payment()
        payment_obj.USER = obj.USER
        payment_obj.ORDER = obj
        payment_obj.payment_status = "pending"
        payment_obj.payment_date = "pending"
        payment_obj.amount = str(total_amount)
        payment_obj.save()


    data.delete()
    return HttpResponse("<script>alert('Order placed successfully');window.location='/user_view_table_reserved_manager#book-a-table'</script>")


def user_View_others_review_ratings(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View Others Reviews"
    data = reviewsandratings.objects.filter(~Q(USER__LOGIN=request.session['lid']))
    return render(request,"user/View_review&ratings.html", {'data':data})

def user_send_review_ratings(request,id):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "Send Rating and Review"
    return render(request, "user/Send_review&ratings.html",{"id":id})

def user_send_review_ratings_post(request,id):
    reviews1 = request.POST['review']
    Rating1 = request.POST['star']
    res = reviewsandratings.objects.filter(USER__LOGIN=request.session['lid'])
    if res.exists():
        reviewsandratings.objects.filter(USER__LOGIN=request.session['lid']).update(ratings = Rating1,date = datetime.datetime.now().strftime("%Y-%m-%d"))
        return HttpResponse("<script>alert('Rating added');window.location='/user_view_prebookingstatus#book-a-table'</script>")
    else:
        obj = reviewsandratings()
        obj.date = datetime.datetime.now().strftime("%Y-%m-%d")
        obj.USER = user.objects.get(LOGIN=request.session['lid'])
        obj.reviews = reviews1
        obj.ratings = Rating1
        obj.ORDER_id = id
        obj.save()
        return HttpResponse("<script>alert('Rating added');window.location='/user_view_prebookingstatus#book-a-table'</script>")

def user_view_prebookingstatus(request):
    if 'lid' not in request.session:
        return HttpResponse("<script>alert('Session has Expired..Login again');window.location='/'</script>")
    request.session['head'] = "View PreBooking Status"
    # res=orderr.objects.filter(USER__LOGIN=request.session['lid'],status='accepted')
    res = payment.objects.filter(ORDER__USER__LOGIN=request.session['lid'],ORDER__status='accepted')
    # print("ressssssssssssssssssssssss",res)

    return render(request,"user/View_Prebookingstatus.html", {"data":res})


#---------- payment --------------

def payment_mode(request,rid):
    if "lid" not in request.session:
        return HttpResponse("<script>alert('Session expired!Login again');window.location='/'</script>")
    data = orderr.objects.get(id=rid)
    print(id)
    request.session['orginalamount'] = data.amount
    request.session['requestid'] = rid
    return render(request,"User/payment_mode.html",{"rid":rid})

def payment_mode_post(request,rid):
    mode = request.POST['RadioGroup1']
    data1 = orderr.objects.filter(id=rid)
    if mode == 'offline':
        payment.objects.filter(ORDER_id=rid).update(payment_date=datetime.datetime.now().date(), payment_status='offline')
        return HttpResponse("<script>alert('Offline Payment');window.location='/user_view_prebookingstatus#book-a-table'</script>")
    else:
        import razorpay

        razorpay_api_key = "rzp_test_MJOAVy77oMVaYv"
        razorpay_secret_key = "MvUZ03MPzLq3lkvMneYECQsk"

        razorpay_client = razorpay.Client(auth=(razorpay_api_key, razorpay_secret_key))

        amount = float(data1[0].amount) * 100
        # amount = float(amount)

        # Create a Razorpay order (you need to implement this based on your logic)
        order_data = {
            'amount': amount,
            'currency': 'INR',
            'receipt': 'order_rcptid_11',
            'payment_capture': '1',  # Auto-capture payment
        }

        # Create an order
        order = razorpay_client.order.create(data=order_data)

        # context = {
        #     'razorpay_api_key': razorpay_api_key,
        #     'amount': order_data['amount'],
        #     'currency': order_data['currency'],
        #     'order_id': order['id'],
        #     'rid': rid
        # }

        return render(request, 'User/UserPayProceed.html', {'razorpay_api_key': razorpay_api_key,
                                                            'amount': order_data['amount'],
                                                            'currency': order_data['currency'],
                                                            'order_id': order['id'],
                                                            'rid': rid
        })


def on_payment_success(request,id):
    data1 = orderr.objects.filter(id=id)

    payment.objects.filter(id=id).update(payment_date = datetime.datetime.now().date(),payment_status = 'online')
    return HttpResponse("<script>alert('Success!');window.location='/user_view_prebookingstatus#book-a-table'</script>")

