import mysql.connector

def save_to_db(gesture, voice, action):
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='gesture_voice'
        )

        cursor = connection.cursor()
        sql = "INSERT INTO commands (gesture, voice, action) VALUES (%s, %s, %s)"
        values = (gesture, voice, action)
        cursor.execute(sql, values)
        connection.commit()

        print("✅ Data inserted successfully!")

    except mysql.connector.Error as err:
        print(f"❌ Error: {err}")

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
