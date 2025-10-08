import unittest
import os
import pandas as pd
from student_system import StudentSystem

class TestStudentSystem(unittest.TestCase):
    
    def setUp(self):
        """Configuración antes de cada test"""
        self.sistema = StudentSystem("test_estudiantes.db")
    
    def tearDown(self):
        """Limpieza después de cada test"""
        if os.path.exists("test_estudiantes.db"):
            os.remove("test_estudiantes.db")
    
    def test_registrar_estudiante_exitoso(self):
        """Test: Registrar estudiante exitosamente"""
        resultado = self.sistema.registrar_estudiante(
            "Juan Pérez", "2023001", "Ingeniería en Sistemas"
        )
        self.assertTrue(resultado)
    
    def test_registrar_estudiante_duplicado(self):
        """Test: No permitir matrículas duplicadas"""
        # Primer registro
        self.sistema.registrar_estudiante("Ana García", "2023002", "Medicina")
        
        # Segundo registro con misma matrícula
        resultado = self.sistema.registrar_estudiante("Carlos López", "2023002", "Derecho")
        self.assertFalse(resultado)
    
    def test_buscar_estudiante_existente(self):
        """Test: Buscar estudiante por matrícula existente"""
        # Registrar estudiante de prueba
        self.sistema.registrar_estudiante("María Rodríguez", "2023003", "Arquitectura")
        
        # Buscar el estudiante
        estudiante = self.sistema.buscar_por_matricula("2023003")
        
        self.assertIsNotNone(estudiante)
        self.assertEqual(estudiante["nombre"], "María Rodríguez")
        self.assertEqual(estudiante["carrera"], "Arquitectura")
    
    def test_buscar_estudiante_no_existente(self):
        """Test: Buscar estudiante por matrícula no existente"""
        estudiante = self.sistema.buscar_por_matricula("9999999")
        self.assertIsNone(estudiante)
    
    def test_obtener_todos_estudiantes(self):
        """Test: Obtener lista de todos los estudiantes"""
        # Registrar varios estudiantes
        estudiantes_prueba = [
            ("Estudiante 1", "2024001", "Carrera A"),
            ("Estudiante 2", "2024002", "Carrera B"),
            ("Estudiante 3", "2024003", "Carrera C")
        ]
        
        for nombre, matricula, carrera in estudiantes_prueba:
            self.sistema.registrar_estudiante(nombre, matricula, carrera)
        
        # Obtener todos los estudiantes
        estudiantes = self.sistema.obtener_todos_estudiantes()
        
        self.assertEqual(len(estudiantes), 3)
        
        # Verificar que todos los estudiantes estén en la lista
        matricula_esperadas = {"2024001", "2024002", "2024003"}
        matricula_obtenidas = {est["matricula"] for est in estudiantes}
        self.assertEqual(matricula_esperadas, matricula_obtenidas)

    def test_migrar_desde_excel(self):
        """Test: Migración de datos desde archivo Excel"""
        # Crear archivo Excel de prueba
        datos_prueba = {
            'nombre': ['Laura Martínez', 'Pedro Sánchez', 'Sofia Castro'],
            'matricula': ['2025001', '2025002', '2025003'],
            'carrera': ['Psicología', 'Administración', 'Diseño Gráfico']
        }
        
        df = pd.DataFrame(datos_prueba)
        df.to_excel('test_estudiantes.xlsx', index=False)
        
        # Ejecutar migración
        resultado = self.sistema.migrar_desde_excel('test_estudiantes.xlsx')
        
        # Verificar resultados
        self.assertEqual(resultado['total'], 3)
        self.assertEqual(resultado['exitosos'], 3)
        self.assertEqual(resultado['errores'], 0)
        
        # Limpiar archivo de prueba
        os.remove('test_estudiantes.xlsx')
        
        # Verificar que los datos se cargaron correctamente
        estudiantes = self.sistema.obtener_todos_estudiantes()
        self.assertEqual(len(estudiantes), 3)

if __name__ == '__main__':
    unittest.main()