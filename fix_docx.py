#!/usr/bin/env python3
"""
Quick fix for docx module error
Run this script to fix the ModuleNotFoundError: No module named 'exceptions' error
"""

import subprocess
import sys

def fix_docx_package():
    print("="*60)
    print("FIXING DOCX PACKAGE")
    print("="*60)
    
    print("\n1. Uninstalling old 'docx' package...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'uninstall', '-y', 'docx'])
        print("   Successfully removed old docx package")
    except subprocess.CalledProcessError:
        print("   Old docx package not found (this is fine)")
    except Exception as e:
        print(f"   Error: {e}")
    
    print("\n2. Installing correct 'python-docx' package...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'python-docx'])
        print("   Successfully installed python-docx")
    except Exception as e:
        print(f"   Error installing python-docx: {e}")
        print("   Try manually: pip install python-docx")
        return False
    
    print("\n3. Verifying installation...")
    try:
        from docx import Document
        print("   SUCCESS! python-docx is working correctly")
        return True
    except ImportError as e:
        print(f"   Error: {e}")
        print("   Please restart your Python kernel/environment and try again")
        return False

if __name__ == "__main__":
    success = fix_docx_package()
    
    print("\n" + "="*60)
    if success:
        print("FIX COMPLETE!")
        print("="*60)
        print("\nYou can now run the notebook.")
        print("If running in Jupyter, restart the kernel first:")
        print("  Kernel -> Restart Kernel")
    else:
        print("FIX INCOMPLETE")
        print("="*60)
        print("\nManual fix:")
        print("  1. pip uninstall docx")
        print("  2. pip install python-docx")
        print("  3. Restart your Python environment")
    print("="*60)
