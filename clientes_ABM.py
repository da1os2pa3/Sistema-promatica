import mysql.connector

class DatosClientes:

    def __init__(self, pantalla):
        self.master = pantalla

    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="sist_prom")

    def consultar_clientes(self, orden=""):

        """👉 buffered=True = MySQL:manda TODO el resultado de una, el cursor lo guarda en memoria.
        ✔ Después podés hacer lo que quieras: otro execute, cerrar cursor, no consumir todo
        SIN errores"""

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = "SELECT * FROM clientes"
            if orden:
                sql += " " + orden
            cur.execute(sql)
            return cur.fetchall()
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def traer_ultimo(self):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            cur.execute("SELECT MAX(codigo) FROM clientes")
            resultado = cur.fetchone()[0]
            return resultado or 0  # 👈 clave
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def insertar_clientes(self, cliente):

        if not cliente.get("codigo"):
            raise ValueError("El código es obligatorio")
        if not cliente.get("apellido"):
            raise ValueError("El apellido es obligatorio")

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            # fecha_ingreso = datetime.strptime(cliente["fecha_ingreso"], '%d/%m/%Y')

            sql = """
                  INSERT INTO clientes (codigo, apellido, nombres, direccion, localidad, provincia, postal, \
                                        telef_pers, telef_trab, mail, fecha_ingreso, sit_fis, cuit, \
                                        observaciones, apenombre) \
                  VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) \
                  """

            valores = (
                cliente["codigo"],
                cliente["apellido"],
                cliente["nombres"],
                cliente["direccion"],
                cliente["localidad"],
                cliente["provincia"],
                cliente["postal"],
                cliente["telef_pers"],
                cliente["telef_trab"],
                cliente["mail"],
                cliente["fecha_ingreso"],
                #fecha_ingreso,
                cliente["sit_fis"],
                cliente["cuit"],
                cliente["observaciones"],
                cliente["apenombre"]
            )

            cur.execute(sql, valores)
            cnn.commit()
            # devolvemos el Id generado del nuevo cliente
            id_nuevo = cur.lastrowid
            return id_nuevo
        except Exception:
            if cnn is not None:
                cnn.rollback()
            raise
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def modificar_clientes(self, cliente):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)

            # Convierto fecha nuevamente de String a Datetime para guardar en SQL
            #fecha_ingreso = datetime.strptime(cliente["fecha_ingreso"], '%d/%m/%Y')

            # genero instruccion sql
            sql = """
                  UPDATE clientes \
                  SET codigo=%s, apellido=%s, nombres=%s, direccion=%s, localidad=%s, provincia=%s, postal=%s, \
                      telef_pers=%s, telef_trab=%s, mail=%s, fecha_ingreso=%s, sit_fis=%s, cuit=%s, \
                      observaciones=%s, apenombre=%s
                  WHERE Id = %s \
                  """

            # Creo tupla valores a partir del diccionario : dame el valor de la clave cliente[codigo]
            # y asi se genera la tupla
            valores = (
                cliente["codigo"],
                cliente["apellido"],
                cliente["nombres"],
                cliente["direccion"],
                cliente["localidad"],
                cliente["provincia"],
                cliente["postal"],
                cliente["telef_pers"],
                cliente["telef_trab"],
                cliente["mail"],
                cliente["fecha_ingreso"],
                #fecha_ingreso,
                cliente["sit_fis"],
                cliente["cuit"],
                cliente["observaciones"],
                cliente["apenombre"],
                cliente["Id"]
            )
            cur.execute(sql, valores)
            cnn.commit()
            return
        except Exception:
            if cnn is not None:
                cnn.rollback()
            raise
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def eliminar_clientes(self, Id):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = "DELETE FROM clientes WHERE Id = %s"
            # 1 parámetro → (valor,)
            # varios → (v1, v2, v3)
            cur.execute(sql, (Id,))
            n = cur.rowcount
            cnn.commit()
            return n
        except Exception:
            if cnn is not None:
                cnn.rollback()
            raise
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def buscar_clientes(self, texto):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = """
                  SELECT * FROM clientes WHERE apellido LIKE %s OR nombres LIKE %s OR apenombre LIKE %s
                  ORDER BY apellido, nombres ASC \
                  """

            param = f"%{texto}%"

            cur.execute(sql, (param, param, param))
            datos = cur.fetchall()
            return datos
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()
