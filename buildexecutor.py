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
    
    # Comando de PyInstaller (CORREGIDO - sin requirements.txt)
    command = [
        "pyinstaller",
        "--name=AutoClicker",
        "--onefile",                    # Un solo archivo ejecutable
        "--windowed",                   # Sin consola (solo ventana GUI)
        "autoclicker.py"
    ]
    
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