#----------------------------------------------------------------------------------------------------(libraries)--------
import psycopg

#----------------------------------------------------------------------------------------------------(The_safer)--------

try:
    # We will put our active code here in the next step
   connection= psycopg.connect( 
       host="localhost",
       port="5432",
       dbname="ecommerce_system",
       user="postgres",
       password="1231")
   print(f"🐘 Connected Successfully - The_code.py:14")
    
   cursor = connection.cursor()
#----------------------------------------------------------------------------------------------------(adding_dummy_values)
# 1. Bring customer 12 back to life first!
   customer_execution = cursor.execute("""INSERT INTO customer (customer_id, email, full_name) VALUES (12, 'Omar@gmail', 'OmarAhmed')""")

    # 2. This works perfectly now!
   product_execution = cursor.execute("""INSERT INTO product(product_id, product_name, description, price, stock_quantity, is_verified) VALUES (111, 'playStation', 'Latest Version 2026', 500, 30, true)""")

    # 3. This will find customer 12 perfectly!
   orders_execution = cursor.execute("""INSERT INTO orders(order_id, customer_id, shipping_address, payment_method, payment_status) VALUES(1, 12, 'NewYork Street', 'cash', true)""")
   
   # The Update Function updates the products
   cursor.execute("""UPDATE product 
   SET stock_quantity=15, price=450
   WHERE product_id=111""")
   # The delete Function deletes the products
   cursor.execute("""
    DELETE FROM orders
    WHERE order_id=1
    """)


# The Save function
   connection.commit()
#----------------------------------------------------------------------------------------------------(printing_customer)
   cursor.execute("""SELECT * FROM customer""")
   customers=cursor.fetchall()
   for i in customers:
       print(i)
#----------------------------------------------------------------------------------------------------(printing_product)
   cursor.execute("""SELECT * FROM product""")
   product=cursor.fetchall()
   for i in product:
       print(i)
#----------------------------------------------------------------------------------------------------(The Safe Condition)
except Exception as error:
    print(f"❌ Something went wrong: {error} - The_code.py:46")