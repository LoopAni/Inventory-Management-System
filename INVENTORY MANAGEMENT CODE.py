# INVENTORY MANAGEMENT
import os
import mysql.connector
import datetime
now = datetime.datetime.now()

def warehouse_mgmt():
 while True:
   print("\t\t\t 1. Insert Product")
   print("\t\t\t 2. Show Product")
   print("\t\t\t 3. Update Product")
   print("\t\t\t 4. Delete Product")
   print("\t\t\t 5. Back (Main Menu)")
   p = int(input("\t\t Enter Your Choice :"))
   if p == 1:
      insert_product()
   if p == 2:
      show_product()
   if p == 3:
      update_product()
   if p == 4:
      delete_product()
   if p == 5:
      break


def order_mgmt():
 while True:
   print("\t\t\t 1. Add Order")
   print("\t\t\t 2. Show Order")
   print("\t\t\t 3. Back (Main Menu)")
   o = int(input("\t\t Enter Your Choice :"))
   if o == 1:
      add_order()
   if o == 2:
      show_order()
   if o == 3:
      break


def market_mgmt():
 while True:
   print("\t\t\t 1. Sale Items")
   print("\t\t\t 2. Show Sales")
   print("\t\t\t 3. Back (Main Menu)")
   s = int (input("\t\t Enter Your Choice :"))
   if s == 1:
     sale_product()
   if s == 2:
     show_sale()
   if s == 3:
      break



def db_mgmt():
 while True:
   print("\t\t\t 1. Database creation")
   print("\t\t\t 2. List Database")
   print("\t\t\t 3. Back (Main Menu)")
   p = int(input("\t\t Enter Your Choice :"))
   if p == 1:
      create_database()
   if p == 2:
      list_database()
   if p == 3:
      break


#db_mgmt
def create_database():
    mydb = mysql.connector.connect(host="localhost", user="root", password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    print(" Creating WAREHOUSE table")
    sql = "CREATE TABLE if not exists product(pcode int(4) PRIMARY KEY,pname char(30) NOT NULL,price float(8,2),pqty int(4),pcat char(30));"
    mycursor.execute(sql)
    print("PRODUCT table created")
    print("Creating ORDER table")
    sql = "CREATE TABLE if not exists orders(orderid int(4)PRIMARY KEY,orderdate DATE,pcode char(30) NOT NULL ,pprice float(8,2),pqty int(4),supplier char(50),pcat char(30));"
    mycursor.execute(sql)
    print("ORDER table created")
    print("Creating SALES table")
    sql = "CREATE TABLE if not exists sales(salesid int(4) PRIMARY KEY,salesdate DATE,pcode char(30) references product(pcode),pprice float(8,2),pqty int(4));"
    mycursor.execute(sql)
    print("SALES table created")


def list_database():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    sql = "show tables;"
    mycursor.execute(sql)
    for i in mycursor:
        print(i)



#warehouse_mgmt

def insert_product():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    sql = "INSERT INTO product(pcode,pname,price,pqty,pcat)values(%s,%s,%s,%s,%s)"
    code = int(input("\t\t Enter product code :"))
    search = "SELECT count(*) FROM product WHERE pcode=%s;"
    val=(code,)
    mycursor.execute(search,val)
    for x in mycursor:
          cnt = x[0]
    if cnt == 0:
       code = int(input("\t\t Enter product code :"))
       name = input("\t\t Enter product name :")
       qty = int(input("\t\t Enter product quantity :"))
       price = int(input("\t\t Enter product unit price :"))
       cat = input("\t\t Enter Product category :")
       val = (code,name,price,qty,cat)
       mycursor.execute(sql,val)
       mydb.commit()
    else:
      print("\t\t Product already exist")



def show_product(): 
    while True:
          print("\t\t\t 1. List all product")
          print("\t\t\t 2. List product code wise")
          print("\t\t\t 3. List product category wise")
          print("\t\t\t 4. Back (Main Menu)")
          s = int(input("\t\t Enter Your Choice :"))
          if s == 1:
              list_product() 
          if s == 2:
              code=int(input(" Enter product code :"))
              list_prcode(code)
          if s == 3:
              cat=input("Enter category :")
              list_prcat(cat)
          if s == 4:
              break
            
#show_product
def list_product():
      mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
      mycursor = mydb.cursor()
      sql = "SELECT * from product"
      mycursor.execute(sql)
      print("\t\t\t\t PRODUCT DETAILS")
      print("\t\t", "-" * 47)
      print("\t\t code name price quantity category")
      print("\t\t", "-" * 47)
      for i in mycursor:
           print("\t\t", i[0], "\t", i[1], "\t", i[2], "\t", i[3], "\t\t", i[4])
      print("\t\t", "-" * 47)


def list_prcode(code):
      mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
      mycursor = mydb.cursor()
      sql = "SELECT * from product WHERE pcode=%s"
      val = (code,)
      mycursor.execute(sql, val)
      print("\t\t\t\t PRODUCT DETAILS")
      print("\t\t", "-" * 47)
      print("\t\t code name price quantity category")
      print("\t\t", "-" * 47)
      for i in mycursor:
          print("\t\t", i[0], "\t", i[1], "\t", i[2], "\t", i[3], "\t\t", i[4])
      print("\t\t", "-" * 47)
    

def list_prcat(cat):
      mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
      mycursor = mydb.cursor()
      print(cat)
      sql="SELECT * from product WHERE pcat =%s"
      val = (cat,)
      mycursor.execute(sql, val)
      clrscr() # type: ignore
      print("\t\t\t\t PRODUCT DETAILS")
      print("\t\t", "-" * 47)
      print("\t\t code name price quantity category")
      print("\t\t", "-" * 47)
      for i in mycursor:
           print("\t\t", i[0], "\t", i[1], "\t", i[2], "\t", i[3], "\t\t", i[4])
      print("\t\t", "-" * 47)





def update_product():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    code = int(input("Enter the product code :"))
    qty = int(input("Enter the quantity :"))
    sql = "UPDATE product SET pqty=pqty+%s WHERE pcode=%s;"
    val = (qty,code)
    mycursor.execute(sql,val)
    mydb.commit()
    print("\t\t Product details updated")



def delete_product():
      mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
      mycursor=mydb.cursor()
      code = int(input("Enter the product code :"))
      sql = "DELETE FROM product WHERE pcode = %s;"
      val = (code,)
      mycursor.execute(sql, val)
      mydb.commit()
      print(mycursor.rowcount,"record(s) deleted")






#order_mgmt
def add_order():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    now = datetime.datetime.now()
    sql = "INSERT INTO orders (orderid, orderdate, pcode, pprice, pqty, supplier, pcat)values(%s,%s,%s,%s,%s,%s,%s)"
    code = int(input("Enter product code :"))
    oid = int(input("Enter order Id: "))
    pqty = int(input("Enter product quantity : "))
    price = float(input("Enter Product unit price: "))
    cat = input("Enter product category: ")
    supplier = input("Enter Supplier details: ") 
    val = (oid, now, code, price, pqty, supplier, cat)
    mycursor.execute(sql, val)
    mydb.commit()

              
def show_order():
   mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
   mycursor = mydb.cursor()
   sql = "SELECT * from orders"
   mycursor.execute(sql)
   print("\t\t\t\t\t\t\t ORDER DETAILS")
   print("-"*85)
   print("orderid date code price quantity supplier category")
   print("-" * 85)
   for i in mycursor:
        print(i[0], "\t", i[1], "\t", i[2], "\t", i[3], "\t", i[4], "\t", i[5], "\t", i[6])
   print("-" * 85)



#market_mgmt
def sale_product():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    pcode = input("Enter product code: ")
    sql = "SELECT count(*) from product WHERE pcode=%s;"
    val = (pcode,)
    mycursor.execute(sql,val)
    for x in mycursor:
        cnt = x[0]
    if cnt != 0 :
        sql = "SELECT * from product WHERE pcode=%s;"
        val = (pcode,)
        mycursor.execute(sql, val)
        for x in mycursor:
             print(x)
             price = int(x[2])
             pqty = int(x[3])
        qty = int(input("Enter no of quantity :"))
        if qty <= pqty:
               total = qty * price
               print("Collect Rs. ", total)
               sql = "INSERT into sales values(%s,%s,%s,%s,%s,%s)"
               val = (int(cnt)+1,datetime.datetime.now(),pcode,price,qty,total)
               mycursor.execute(sql,val)
               sql = "UPDATE product SET pqty=pqty-%s WHERE pcode=%s"
               val = (qty, pcode)
               mycursor.execute(sql, val)
               mydb.commit()
        else:
               print("Product is not available")


def show_sale():
    mydb = mysql.connector.connect(host="localhost", user="root",password="Sanhabts@13", database="inventory")
    mycursor = mydb.cursor()
    sql = "SELECT * FROM sales"
    mycursor.execute(sql)
    print("\t\t\t\t SALES DETAILS")
    print("-" * 80)
    print("Sales ID Date Product Code Price Quantity Total")
    print("-" * 80)
    for x in mycursor:
         print(x[0], "\t", x[1], "\t", x[2], "\t", x[3], "\t\t", x[4], "\t\t", x[5])
    print("-" * 80)






#Main
def menu():
    c='y'
    while(c=='y'):
        print("\t\t\t INVENTORY MANAGEMENT")
        print("\t\t\t ****************\n")
        print("\t\t 1. DATABASE")
        print("\t\t 2. WAREHOUSE MANAGEMENTT")
        print("\t\t 3. ORDER MANAGEMENT")
        print("\t\t 4. MARKET MANAGEMENT")
        print("\t\t 5. EXIT\n")
        n = int(input("Enter your choice :"))
        if n == 1:
           db_mgmt()
        if n == 2:
           warehouse_mgmt()
        if n == 3:
           order_mgmt()
        if n == 4:
           market_mgmt()
        if n == 5:
           break
c=input("Do you want to continue or not: ")
menu()
