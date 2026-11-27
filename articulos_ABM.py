import mysql.connector

class DatosArtic:

    def __init__(self, pantalla):

        self.master = pantalla

    @staticmethod
    def get_connection():
        return mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="",
            database="sist_prom"
        )

    def consultar_articulo(self, orden=""):

        """
        # cursor.fetchall() recupera todas las filas del resultado de una consulta. Devuelve todas
        # las filas como una "lista". Se devuelve una lista vacía si no hay ningún registro para recuperar.
        # cursor.fetchmany(size)devuelve el número de filas especificadas por size el argumento. Cuando
        # se llama repetidamente, este método recupera el siguiente conjunto de filas del resultado de una
        # consulta y devuelve una lista de tuplas. Si no hay más filas disponibles, devuelve una lista vacía.
        # cursor.fetchone()El método devuelve un solo registro o Ninguno si no hay más filas disponibles.
        """

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = "SELECT * FROM articulos "
            if orden:
                sql += " "+orden
            cur.execute(sql)
            return cur.fetchall()
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def insertar_articulo(self, articulo):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = """
                  INSERT INTO articulos (codigo, descripcion, marca, rubro, codbar, costodolar, iva, percep, porcgan, 
                                         observa, ultact, costohist, imagen) 
                  VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) 
                  """

            valores = (
                articulo["codigo"],
                articulo["descripcion"],
                articulo["marca"],
                articulo["rubro"],
                articulo["codbar"],
                articulo["costodolar"],
                articulo["iva"],
                articulo["percep"],
                articulo["porcgan"],
                articulo["observa"],
                articulo["ultact"],
                articulo["costohist"],
                articulo["imagen"]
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

    def modificar_articulo(self, articulo):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)

            sql = ('''UPDATE articulos 
                SET codigo=%s, 
                    descripcion=%s,
                    marca=%s, 
                    rubro=%s, 
                    codbar=%s, 
                    costodolar=%s, 
                    iva=%s, 
                    percep=%s, 
                    porcgan=%s, 
                    observa=%s,
                    ultact=%s, 
                    costohist=%s,
                    imagen=%s
                WHERE Id=%s''')

            valores = (
                articulo["codigo"],
                articulo["descripcion"],
                articulo["marca"],
                articulo["rubro"],
                articulo["codbar"],
                articulo["costodolar"],
                articulo["iva"],
                articulo["percep"],
                articulo["porcgan"],
                articulo["observa"],
                articulo["ultact"],
                articulo["costohist"],
                articulo["imagen"],
                articulo["Id"]
            )

            cur.execute(sql, valores)
            #n = cur.rowcount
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

    def eliminar_articulo(self, Id):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            sql = '''DELETE FROM articulos WHERE Id = {}'''.format(Id)
            cur.execute(sql)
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

    def consultar_informa(self):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            # Devuelve el registro de la tabla Informa
            cur.execute("SELECT * FROM informa WHERE 1")
            datos_inf = cur.fetchall()
            return datos_inf
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def buscar_entabla(self, argumento):

        cnn = None
        cur = None
        try:
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            cur.execute("SELECT * FROM articulos " + argumento)
            datos = cur.fetchall()
            return datos
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()

    def combo_input(self, xcampo, xtabla, xorden):

        cnn = None
        cur = None
        try:
            """ Llenar un combobox con datos de una tabla. Paso el campo, la tabla y el orden de los datos """
            cnn = self.get_connection()
            cur = cnn.cursor(buffered=True)
            cur.execute("SELECT " + xcampo + " FROM " + xtabla + " ORDER BY " + xorden)
            result = cur.fetchall()
            return result
        finally:
            if cur is not None:
                cur.close()
            if cnn is not None:
                cnn.close()
