import mysql.connector
from datetime import datetime

db=mysql.connector.connect(host="localhost",user="root",passwd="12345",database='hospitalbilling')
mycursor=db.cursor()

def add_medicine():
    try:
        label_no = int(input("Enter Label Number: "))
        item_name = input("Enter Item/Medicine  Name: ")
        manufacturer = input("Enter Manufacturer: ")
        batch_no = input("Enter Batch Number: ")
        quantity = int(input("Enter Quantity you have: "))
        unit = input("Enter Unit (e.g., mg, ml): ")
        rate = float(input("Enter Rate: "))
        gst = float(input("Enter GST (%): "))

        # SQL query to insert data into Medicines table
        insert_query = """
        INSERT INTO Medicines (label_no, item_name, manufacturer, batch_no, quantity, unit, rate, gst)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        medicine_data = (label_no, item_name, manufacturer, batch_no, quantity, unit, rate, gst)

        # Execute the query
        mycursor.execute(insert_query, medicine_data)
        db.commit()

        print(f"{mycursor.rowcount} records inserted successfully into Medicines table.")

    except mysql.connector.Error as err:
        print(f"Error: {err}")
    except ValueError:
        print("Invalid input. Please enter the correct data types.")

def delete_medicine():
    try:
        label_no = int(input("Enter the Label Number of the medicine to delete: "))

        check_query = "SELECT * FROM Medicines WHERE label_no = %s"
        mycursor.execute(check_query, (label_no,))
        medicine = mycursor.fetchone()
        if not medicine:
            print("No medicine found with this label number.")
            return
        
        confirm = input(f"Are you sure you want to delete medicine '{medicine[1]}'? (y/n): ").strip().lower()
        if confirm != 'y':
            print("Deletion cancelled.")
            return
        
        delete_query = "DELETE FROM Medicines WHERE label_no = %s"
        mycursor.execute(delete_query, (label_no,))
        db.commit()
        print("Medicine deleted successfully.")
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    except ValueError:
        print("Invalid input. Please enter the correct label number.")

def update_medicine():
    try:
        label_no = int(input("Enter the Label Number of the medicine to update: "))


        check_query = "SELECT * FROM Medicines WHERE label_no = %s"
        mycursor.execute(check_query, (label_no,))
        medicine = mycursor.fetchone()
        if not medicine:
            print("No medicine found with this label number.")
            return
        
        print(f"Current information: {medicine}")
        
        new_quantity = int(input("Enter new Quantity (or press Enter to skip): ") or medicine[4])
        new_rate = float(input("Enter new Rate (or press Enter to skip): ") or medicine[6])
        

        update_query = """
        UPDATE Medicines
        SET quantity = %s, rate = %s
        WHERE label_no = %s
        """
        mycursor.execute(update_query, (new_quantity, new_rate, label_no))
        db.commit()
        
        print("Medicine updated successfully.")
        
    except mysql.connector.Error as err:
        print(f"Error: {err}")
    except ValueError:
        print("Invalid input. Please enter the correct data types.")



db.close()