import pymysql

#mysql://root:nKHIYbvSJpMGZJpUNsbdWCDasJngqlsW@caboose.proxy.rlwy.net:10222/railway

# CONNECTION PARAMETERS
servidor = "caboose.proxy.rlwy.net"
user = "root"
passw = "nKHIYbvSJpMGZJpUNsbdWCDasJngqlsW"
database = "railway"
port = 10222


try:
    conexion = pymysql.connect (
        host = servidor,
        user = user,
        password = passw,
        database = database,
        port = port,
        charset="utf8mb4",
        cursorclass=pymysql.cursors.Cursor
    )

    cursor = conexion.cursor()

    while True:
        print("\n Console CRUD")
        print("1. Create an user")
        print("2. Read users")
        print("3. Update a user")
        print("4. Delete a user")
        print("5. Exit")

        opcion = input("Choose an option: ")

        if opcion == "1":
            nombre = input("Name: ")
            telefono = input("Phone: ")

            sql = "INSERT INTO usuarios (nombre, telefono) VALUES (%s, %s);"

            cursor.execute(sql, (nombre, telefono))
            conexion.commit()
            print("User successfully created")

        elif opcion == "2":
            cursor.execute("SELECT * FROM usuarios")
            resultados = cursor.fetchall()

            print("User list: ")
            for fila in resultados:
                print(f"ID: {fila[0]} Name: {fila[1]} Phone: {fila[2]}")   
        elif opcion == "3":
            id_usuario = input("User ID to modify: ")
            nuevo_nombre = input("New name: ")
            nuevo_telefono = input("New phone: ")

            sql = "UPDATE usuarios SET nombre = %s, telefono = %s WHERE id=%s"

            cursor.execute(sql, (nuevo_nombre, nuevo_telefono, id_usuario))
            conexion.commit()
            print("User successfully updated")


        elif opcion == "4":
            id_usuario = input("User ID to delete: ")
            sql = " DELETE FROM usuarios WHERE id= %s"

            cursor.execute(sql, (id_usuario))
            conexion.commit()
            print("User successfully deleted")

        elif opcion == "5":
            print("Exited the system")
            break
        else:
            print("Invalid option, try again!")


except pymysql.MySQLError as e:
    print("An error occurred:", e)    

finally:
    if "conexion" in locals() and conexion.open:
        conexion.close()
        print("\nConnection closed.")
