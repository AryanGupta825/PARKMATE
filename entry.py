
import mysql.connector
import datetime
from up import prg  # This is where the webcam code is located

# ✅ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@123",
    database="parking_db"
)
cursor = conn.cursor(buffered=True)  # ✅ Use buffered cursor to handle results properly

def process_entry():
    """ Reads plate number, stores entry time, and allocates parking slot """
    plate_number = prg()  # Use the prg() function to get plate number from webcam

    if not plate_number:
        print("Error: No plate detected!")
        return

    # ✅ Check if plate number already exists in the database
    cursor.execute("SELECT * FROM parking_records WHERE plate_number = %s", (plate_number,))
    result = cursor.fetchone()

    if result:
        print(f"Error: {plate_number} is already parked.")
        return

    # ✅ Find an available parking slot
    cursor.execute("SELECT parking_slot FROM parking_records WHERE exit_time IS NULL ORDER BY parking_slot DESC LIMIT 1")
    last_slot = cursor.fetchone()

    if last_slot:
        parking_slot = last_slot[0] + 1
    else:
        parking_slot = 1

    # ✅ Store entry time and parking slot in the database
    entry_time = datetime.datetime.now()
    cursor.execute(
        "INSERT INTO parking_records (plate_number, entry_time, parking_slot) VALUES (%s, %s, %s)",
        (plate_number, entry_time, parking_slot)
    )
    conn.commit()

    print(f"Stored: {plate_number} | Slot: {parking_slot} | Time: {entry_time}")

# ✅ Run Entry Process
process_entry()

# ✅ Close the database connection
cursor.close()
conn.close()


