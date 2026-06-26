#----------------------------------------------------------------------------------------------------(libraries)--------
import psycopg
import code_automation_test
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
   customer_execution = cursor.execute("""INSERT INTO customer (customer_id, email, full_name) VALUES (12, 'Omar@gmail', 'OmarAhmed')
   ON CONFLICT (customer_id) DO NOTHING""")

    # 2. This works perfectly now!
   product_execution = cursor.execute("""INSERT INTO product(product_id, product_name, description, price, stock_quantity, is_verified) VALUES (111, 'playStation', 'Latest Version 2026', 500, 30, true)
   ON CONFLICT (product_id) DO NOTHING""")

    # 3. This will find customer 12 perfectly!
   orders_execution = cursor.execute("""INSERT INTO orders(order_id, customer_id, shipping_address, payment_method, payment_status) VALUES(1, 12, 'NewYork Street', 'cash', true)
   ON CONFLICT (order_id) DO NOTHING""")
#----------------------------------------------------------------------------------------------------(printing_customer_before)
   print(f"the customer Before - The_code.py:30")
   cursor.execute("""SELECT * FROM customer""")
   customers=cursor.fetchall()
   for i in customers:
       print(i)
#----------------------------------------------------------------------------------------------------(printing_product__before)
   print("the product Before - The_code.py:36")
   cursor.execute("""SELECT * FROM product""")
   product=cursor.fetchall()
   for i in product:
       print(i)
#----------------------------------------------------------------------------------------------------(printing_orders_before)
   print("the Order Before - The_code.py:42")
   cursor.execute("""SELECT * FROM orders""")
   orders=cursor.fetchall()
   for i in orders:
       print(i)
   print("\n - The_code.py:47")
#------------------------------------------------------------------------------------------------------------------------------
   # The Update Function updates the products
   cursor.execute("""UPDATE product 
   SET stock_quantity=15, price=450
   WHERE product_id=111""")
   # The delete Function deletes the products
  # cursor.execute("""
   # DELETE FROM orders
   # WHERE order_id=1
   # """)
#----------------------------------------------------------------------------------------------------(SQL_INNER_JOIN)
   print("\n✨  LIVE INVOICE DATA  ✨ - The_code.py:59")
   cursor.execute("""
        SELECT orders.order_id, customer.full_name, customer.email, orders.shipping_address
        FROM orders
        INNER JOIN customer ON orders.customer_id = customer.customer_id;
    """)
    
   joined_data = cursor.fetchall()
   for row in joined_data:
        print(f"Order #{row[0]}: {row[1]} ({row[2]}) ordered to {row[3]}")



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
#----------------------------------------------------------------------------------------------------(printing_product)
   cursor.execute("""SELECT * FROM orders""")
   orders=cursor.fetchall()
   for i in orders:
       print(i)
#----------------------------------------------------------------------------------------------------(The Safe Condition)
except Exception as error:
    print(f"❌ Something went wrong: {error} - The_code.py:76")