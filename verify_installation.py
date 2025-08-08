#!/usr/bin/env python3
"""
Verifica installazione CSM prima del test audio
Controllo step-by-step di tutti i componenti
"""

import os
import sys
import subprocess

def check_python_version():
    """Verifica Python 3.10"""
    print("🐍 Verifica Python...")
    
    version = sys.version_info
    print(f"   Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor == 10:
        print("   ✅ Python 3.10 OK")
        return True
    else:
        print(f"   ⚠️  Python 3.10 raccomandato (hai {version.major}.{version.minor})")
        return True  # Non critico, ma raccomandata versione 3.10

def check_virtual_env():
    """Verifica ambiente virtuale attivato"""
    print("\n📦 Verifica ambiente virtuale...")
    
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        venv_path = sys.prefix
        print(f"   ✅ Ambiente virtuale attivo: {venv_path}")
        return True
    else:
        print("   ❌ Ambiente virtuale NON attivo")
        print("   💡 Attiva con: .venv\\Scripts\\activate")
        return False

def check_torch_installation():
    """Verifica installazione PyTorch"""
    print("\n🔥 Verifica PyTorch...")
    
    try:
        import torch
        import torchaudio
        
        print(f"   ✅ PyTorch {torch.__version__}")
        print(f"   ✅ TorchAudio {torchaudio.__version__}")
        
        # Verifica CUDA
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            print(f"   🚀 CUDA disponibile: {gpu_name}")
        else:
            print("   ⚠️  CUDA non disponibile (userà CPU)")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ PyTorch non installato: {e}")
        return False

def check_csm_imports():
    """Verifica import CSM"""
    print("\n🎵 Verifica import CSM...")
    
    try:
        # Import base
        from generator import load_csm_1b
        print("   ✅ generator.load_csm_1b")
        
        from models import Model
        print("   ✅ models.Model")
        
        return True
        
    except ImportError as e:
        print(f"   ❌ Import CSM fallito: {e}")
        print("   💡 Controlla di essere nella cartella csm/")
        print("   💡 Installa dipendenze: pip install -r requirements.txt")
        return False

def check_huggingface_auth():
    """Verifica autenticazione Hugging Face"""
    print("\n🤗 Verifica Hugging Face...")
    
    try:
        import huggingface_hub
        print(f"   ✅ huggingface-hub {huggingface_hub.__version__}")
        
        # Controlla se è loggato
        try:
            from huggingface_hub import HfApi
            api = HfApi()
            user_info = api.whoami()
            
            if user_info:
                username = user_info.get('name', 'Unknown')
                print(f"   ✅ Login OK: {username}")
                return True
            else:
                print("   ⚠️  Login HF non verificabile")
                return True
                
        except Exception:
            print("   ❌ Non loggato su Hugging Face")
            print("   💡 Login: huggingface-cli login")
            return False
            
    except ImportError:
        print("   ❌ huggingface-hub non installato")
        print("   💡 Installa: pip install huggingface-hub")
        return False

def check_environment_variables():
    """Verifica variabili ambiente"""
    print("\n🌍 Verifica variabili ambiente...")
    
    # NO_TORCH_COMPILE per Mimi
    no_compile = os.environ.get('NO_TORCH_COMPILE')
    if no_compile == '1':
        print("   ✅ NO_TORCH_COMPILE=1")
        return True
    else:
        print("   ⚠️  NO_TORCH_COMPILE non impostata")
        print("   💡 Imposta: set NO_TORCH_COMPILE=1")
        return False

def check_file_structure():
    """Verifica struttura file"""
    print("\n📁 Verifica struttura file...")
    
    required_files = [
        "generator.py",
        "models.py", 
        "requirements.txt",
        ".venv",
        "test_csm_basic.py"
    ]
    
    all_present = True
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} mancante")
            all_present = False
    
    if not all_present:
        print("   💡 Controlla di essere nella cartella csm/")
        print("   💡 Riesegui setup se necessario")
    
    return all_present

def main():
    """Verifica completa installazione"""
    print("🔍 VERIFICA INSTALLAZIONE CSM")
    print("=" * 40)
    print("Controllo tutti i componenti prima del test audio")
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("Virtual Environment", check_virtual_env), 
        ("PyTorch", check_torch_installation),
        ("CSM Imports", check_csm_imports),
        ("Hugging Face", check_huggingface_auth),
        ("Environment Variables", check_environment_variables),
        ("File Structure", check_file_structure)
    ]
    
    results = {}
    critical_failed = 0
    
    critical_checks = ["Virtual Environment", "PyTorch", "CSM Imports"]
    
    for check_name, check_func in checks:
        print("-" * 50)
        results[check_name] = check_func()
        
        if not results[check_name] and check_name in critical_checks:
            critical_failed += 1
    
    # Risultato finale
    print("\n" + "=" * 50)
    print("📊 RISULTATO VERIFICA")
    print("=" * 50)
    
    passed = sum(results.values())
    total = len(results)
    
    for check_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        critical = "🔥" if check_name in critical_checks else "⚠️ "
        print(f"{critical} {check_name}: {status}")
    
    print(f"\nTotale: {passed}/{total} controlli superati")
    
    if critical_failed == 0:
        print("\n🎉 TUTTO PRONTO PER IL TEST!")
        print("💡 Esegui ora: python test_csm_basic.py")
    else:
        print(f"\n❌ {critical_failed} controlli critici falliti")
        print("🔧 Risolvi i problemi critici prima del test")
        
        print("\n📋 CHECKLIST RISOLUZIONE:")
        if not results.get("Virtual Environment"):
            print("   1. Attiva ambiente: .venv\\Scripts\\activate")
        if not results.get("PyTorch"):  
            print("   2. Reinstalla dipendenze: pip install -r requirements.txt")
        if not results.get("CSM Imports"):
            print("   3. Controlla di essere in cartella csm/")
        if not results.get("Hugging Face"):
            print("   4. Login HF: huggingface-cli login")
        if not results.get("Environment Variables"):
            print("   5. Imposta: set NO_TORCH_COMPILE=1")

if __name__ == "__main__":
    main()