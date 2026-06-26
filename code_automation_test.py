#----------------------------------------------------------------------------------------------------(libraries)--------
import psycopg

#----------------------------------------------------------------------------------------------------(The_safer)--------
try:
    connection = psycopg.connect( 
        host="localhost",
        port="5432",
        dbname="ecommerce_system",
        user="postgres",
        password="1231")
    print(f"🐘 Connected Successfully - code_automation_test.py:12")
    
    cursor = connection.cursor()

#----------------------------------------------------------------------------------------------------(Creating_the_Robot)
    # 1. We build the "Brain" (The Function)
    cursor.execute("""
    CREATE OR REPLACE FUNCTION reduce_stock()
    RETURNS TRIGGER AS $$
    BEGIN
        UPDATE product
        SET stock_quantity = stock_quantity - NEW.quantity
        WHERE product_id = NEW.product_id;
        RETURN NEW;
    END;
    $$ LANGUAGE plpgsql;
    """)

    # 2. We build the "Sensor" (The Trigger)
    cursor.execute("""
    CREATE OR REPLACE TRIGGER automatic_stock_reducer
    AFTER INSERT ON order_items
    FOR EACH ROW
    EXECUTE FUNCTION reduce_stock();
    """)

#----------------------------------------------------------------------------------------------------(Testing_the_Robot)
    print("\n📦 Checking current PlayStation stock before purchase...")
    cursor.execute("SELECT stock_quantity FROM product WHERE product_id = 111")
    result_before = cursor.fetchone()
    
    if result_before:
        print("Initial Stock:", result_before[0])
    else:
        print("Initial Stock: Product not found!")

    print("\n🛒 Simulating a customer checkout: Buying 3 PlayStations...")
    cursor.execute("""
        INSERT INTO order_items (order_item_id, order_id, product_id, quantity)
        VALUES (1, 1, 111, 3)
        ON CONFLICT (order_item_id) DO NOTHING;
    """)

    print("\n📉 Checking stock after purchase to see the Robot's work...")
    cursor.execute("SELECT stock_quantity FROM product WHERE product_id = 111")
    result_after = cursor.fetchone()
    
    if result_after:
        print("Updated Stock:", result_after[0])
    else:
        print("Updated Stock: Product not found!")

    # Ensure this is indented exactly like the code above!
    connection.commit()

#----------------------------------------------------------------------------------------------------(The Safe Condition)
except Exception as error:
    print(f"❌ Something went wrong: {error} - code_automation_test.py")