import pandas as pd
import sqlite3
import os

class StudentSystem:
    def __init__(self, db_name="estudiantes.db"):
        self.db_name = db_name
        self._inicializar_base_datos()
    
    def _inicializar_base_datos(self):
        """Inicializa la base de datos y crea la tabla si no existe"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS estudiantes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                matricula TEXT UNIQUE NOT NULL,
                carrera TEXT NOT NULL,
                fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def registrar_estudiante(self, nombre, matricula, carrera):
        """Registra un nuevo estudiante en la base de datos"""
        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO estudiantes (nombre, matricula, carrera)
                VALUES (?, ?, ?)
            ''', (nombre, matricula, carrera))
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False  # Matrícula duplicada
        except Exception as e:
            print(f"Error al registrar estudiante: {str(e)}")
            return False
    
    def obtener_todos_estudiantes(self):
        """Obtiene todos los estudiantes registrados"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute('SELECT nombre, matricula, carrera FROM estudiantes')
        estudiantes = cursor.fetchall()
        
        conn.close()
        
        return [
            {"nombre": est[0], "matricula": est[1], "carrera": est[2]}
            for est in estudiantes
        ]
    
    def buscar_por_matricula(self, matricula):
        """Busca un estudiante por su matrícula"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        cursor.execute(
            'SELECT nombre, matricula, carrera FROM estudiantes WHERE matricula = ?',
            (matricula,)
        )
        
        resultado = cursor.fetchone()
        conn.close()
        
        if resultado:
            return {
                "nombre": resultado[0],
                "matricula": resultado[1],
                "carrera": resultado[2]
            }
        return None
    
    def migrar_desde_excel(self, archivo_excel):
        """Migra datos desde un archivo Excel a la base de datos"""
        try:
            # Leer el archivo Excel
            df = pd.read_excel(archivo_excel)
            
            # Verificar que las columnas requeridas existan
            columnas_requeridas = ['nombre', 'matricula', 'carrera']
            for columna in columnas_requeridas:
                if columna not in df.columns:
                    raise ValueError(f"Falta la columna requerida: {columna}")
            
            resultados = {
                'total': len(df),
                'exitosos': 0,
                'errores': 0,
                'errores_detalle': []
            }
            
            # Procesar cada fila
            for index, fila in df.iterrows():
                try:
                    nombre = str(fila['nombre']).strip()
                    matricula = str(fila['matricula']).strip()
                    carrera = str(fila['carrera']).strip()
                    
                    if self.registrar_estudiante(nombre, matricula, carrera):
                        resultados['exitosos'] += 1
                    else:
                        resultados['errores'] += 1
                        resultados['errores_detalle'].append(
                            f"Fila {index + 2}: Matrícula duplicada - {matricula}"
                        )
                        
                except Exception as e:
                    resultados['errores'] += 1
                    resultados['errores_detalle'].append(
                        f"Fila {index + 2}: Error - {str(e)}"
                    )
            
            return resultados
            
        except Exception as e:
            raise e