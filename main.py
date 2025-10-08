import pandas as pd
from student_system import StudentSystem

def main():
    sistema = StudentSystem()
    
    while True:
        print("\n=== SISTEMA DE REGISTRO DE ESTUDIANTES ===")
        print("1. Registrar estudiante")
        print("2. Mostrar todos los estudiantes")
        print("3. Buscar estudiante por matrícula")
        print("4. Migrar datos desde Excel")
        print("5. Salir")
        
        opcion = input("\nSeleccione una opción: ")
        
        if opcion == "1":
            registrar_estudiante(sistema)
        elif opcion == "2":
            mostrar_estudiantes(sistema)
        elif opcion == "3":
            buscar_estudiante(sistema)
        elif opcion == "4":
            migrar_desde_excel(sistema)
        elif opcion == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

def registrar_estudiante(sistema):
    print("\n--- REGISTRAR NUEVO ESTUDIANTE ---")
    nombre = input("Nombre completo: ")
    matricula = input("Matrícula: ")
    carrera = input("Carrera: ")
    
    if sistema.registrar_estudiante(nombre, matricula, carrera):
        print("✅ Estudiante registrado exitosamente")
    else:
        print("❌ Error: La matrícula ya existe")

def mostrar_estudiantes(sistema):
    estudiantes = sistema.obtener_todos_estudiantes()
    if not estudiantes:
        print("\nNo hay estudiantes registrados")
        return
    
    print(f"\n--- LISTA DE ESTUDIANTES ({len(estudiantes)} registros) ---")
    for estudiante in estudiantes:
        print(f"Matrícula: {estudiante['matricula']}")
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Carrera: {estudiante['carrera']}")
        print("-" * 40)

def buscar_estudiante(sistema):
    matricula = input("\nIngrese la matrícula a buscar: ")
    estudiante = sistema.buscar_por_matricula(matricula)
    
    if estudiante:
        print("\n--- ESTUDIANTE ENCONTRADO ---")
        print(f"Matrícula: {estudiante['matricula']}")
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Carrera: {estudiante['carrera']}")
    else:
        print("❌ Estudiante no encontrado")

def migrar_desde_excel(sistema):
    archivo = "estudiantes.xlsx"
    try:
        resultado = sistema.migrar_desde_excel(archivo)
        print(f"\n--- MIGRACIÓN COMPLETADA ---")
        print(f"Total procesados: {resultado['total']}")
        print(f"Registros exitosos: {resultado['exitosos']}")
        print(f"Errores: {resultado['errores']}")
        
        if resultado['errores_detalle']:
            print("\nErrores detallados:")
            for error in resultado['errores_detalle']:
                print(f"  - {error}")
                
    except FileNotFoundError:
        print(f"❌ Error: No se encontró el archivo {archivo}")
    except Exception as e:
        print(f"❌ Error durante la migración: {str(e)}")

if __name__ == "__main__":
    main()