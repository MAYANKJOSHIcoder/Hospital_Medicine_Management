import mysql.connector



connection = mysql.connector.connect(host='localhost',user='root',password='12345')

if connection.is_connected():

    cursor = connection.cursor()

    cursor.execute("CREATE DATABASE IF NOT EXISTS HospitalBilling;")

    cursor.execute("USE HospitalBilling;")

    create_table_query = """
    CREATE TABLE IF NOT EXISTS Medicine (
        label_no INT PRIMARY KEY,
        item_name VARCHAR(100) NOT NULL,
        manufacturer VARCHAR(100) NOT NULL,
        batch_no VARCHAR(50) NOT NULL,
        quantity INT NOT NULL,
        unit VARCHAR(20) NOT NULL,
        rate DECIMAL(10, 2) NOT NULL,
        gst DECIMAL(5, 2) NOT NULL
    );
    """

    cursor.execute(create_table_query)
    print("HospitalBilling database created successfully.")
    print("Medicines table created successfully.")


