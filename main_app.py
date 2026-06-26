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
    
    cursor = connection.cursor()

    # 🏪 THE LIVE APP LOOP
    while True:
        print("\n🏪  ECOMMERCE MANAGEMENT SYSTEM  🏪 - main_app.py:17")
        print("1. View All Products 📦 - main_app.py:18")
        print("2. Restock a Product 🔄 - main_app.py:19")
        print("3. Exit Store Backend 🚪 - main_app.py:20")
        
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            print("\n📋 Current Warehouse Inventory: - main_app.py:25")
            cursor.execute("SELECT product_id, product_name, stock_quantity, price FROM product")
            for prod in cursor.fetchall():
                print(f"ID: {prod[0]} | Name: {prod[1]} | Stock: {prod[2]} | Price: ${prod[3]} - main_app.py:28")
                
        elif choice == "2":
            # 🚨 We will write the dynamic update code here in the next step!
            print("\nRestock functionality coming up next! - main_app.py:32")
            
        elif choice == "3":
            print("\nShutting down system. Goodbye! 💤 - main_app.py:35")
            break
        else:
            print("❌ Invalid option. Please choose 1, 2, or 3. - main_app.py:38")

    connection.commit()

except Exception as error:
    print(f"❌ Something went wrong: {error} - main_app.py:43")