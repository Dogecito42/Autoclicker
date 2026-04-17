#!/usr/bin/env python3
"""
Script para crear el ejecutable del AutoClicker
Uso: python build_exe.py
"""

import os
import sys
import subprocess

def build_executable():
    """Construye el ejecutable usando PyInstaller"""
    
    print("=" * 60)
    print("AutoClicker Pro - Generador de Ejecutable")
    print("=" * 60)
    print()
    
    # Verificar que PyInstaller está instalado
    try:
        import PyInstaller
        print("✓ PyInstaller encontrado")
    except ImportError:
        print("✗ PyInstaller no encontrado. Instalando...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
        print("✓ PyInstaller instalado")
    
    print()
    print("Construyendo ejecutable...")
    print()
    
    # Limpiar carpetas anteriores
    import shutil
    for folder in ['build', 'dist', '__pycache__']:
        if os.path.exists(folder):
            print(f"🗑️  Limpiando carpeta: {folder}")
            shutil.rmtree(folder)
    
    # Eliminar .spec antiguo
    spec_file = 'AutoClicker.spec'
    if os.path.exists(spec_file):
        print(f"🗑️  Eliminando: {spec_file}")
        os.remove(spec_file)
    
    print()
    
    # Verificar si existe un icono personalizado
    icon_file = None
    possible_icons = ["icon.ico", "autoclicker.ico", "app.ico"]
    
    for icon in possible_icons:
        if os.path.exists(icon):
            icon_file = icon
            print(f"✓ Icono encontrado: {icon}")
            break
    
    if not icon_file:
        print("ℹ️  No se encontró icono personalizado (se usará el predeterminado)")
    
    # Comando de PyInstaller (CORREGIDO - sin requirements.txt)
    command = [
        "pyinstaller",
        "--name=AutoClicker",
        "--onefile",                    # Un solo archivo ejecutable
        "--windowed",                   # Sin consola (solo ventana GUI)
    ]
    
    # Agregar icono si existe (ANTES del archivo .py)
    if icon_file:
        command.append(f"--icon={icon_file}")
    
    # Agregar archivo fuente al final
    command.append("autoclicker.py")
    
    # Mostrar comando para depuración
    print()
    print("📝 Comando PyInstaller:")
    print("   " + " ".join(command))
    print()
    
    try:
        subprocess.check_call(command)
        print()
        print("=" * 60)
        print("✓ ¡Ejecutable creado exitosamente!")
        print("=" * 60)
        print()
        print("El ejecutable se encuentra en:")
        print("  → dist/AutoClicker.exe (Windows)")
        print("  → dist/AutoClicker (Linux/Mac)")
        print()
    except subprocess.CalledProcessError as e:
        print()
        print("=" * 60)
        print("✗ Error al crear el ejecutable")
        print("=" * 60)
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    build_executable()