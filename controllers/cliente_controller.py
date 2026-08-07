from database.conexion import conectar

def insertar_cliente(cliente):
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        sql = "INSERT INTO djrl.cliente (id_persona) VALUES (?)"
        cursor.execute(sql, (cliente.id_persona,))
        conexion.commit()
        print("Cliente insertado correctamente")
    except Exception as e:
        print("Error al insertar cliente:", e)
    finally:
        cursor.close()
        conexion.close()

def buscar_cliente(id_persona):
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        sql = "SELECT p.id_persona, p.tipo_persona, p.nombres, p.apaterno, p.amaterno, p.estado FROM djrl.persona p WHERE p.id_persona = ?"
        cursor.execute(sql, (id_persona,))
        row = cursor.fetchone()
        return row
    except Exception as e:
        print("Error al buscar cliente:", e)
        return None
    finally:
        cursor.close()
        conexion.close()

def actualizar_cliente(id_persona, nombre, apellido, documento):
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        sql = "UPDATE djrl.persona SET nombres = ?, apaterno = ?, numero_documento = ? WHERE id_persona = ?"
        cursor.execute(sql, (nombre, apellido, documento, id_persona))
        conexion.commit()
        print("Cliente actualizado correctamente")
    except Exception as e:
        print("Error al actualizar cliente:", e)
    finally:
        cursor.close()
        conexion.close()

def eliminar_cliente(id_persona):
    conexion = conectar()
    cursor = conexion.cursor()
    try:
        sql = "DELETE FROM djrl.cliente WHERE id_persona = ?"
        cursor.execute(sql, (id_persona,))
        conexion.commit()
        print("Cliente eliminado correctamente")
    except Exception as e:
        print("Error al eliminar cliente:", e)
    finally:
        cursor.close()
        conexion.close()
