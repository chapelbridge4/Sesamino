#!/usr/bin/env python3
"""
Test base per CSM (Sesame) - Seguendo documentazione ufficiale
Genera un semplice file audio per verificare che CSM funzioni
"""

import os
import sys
import time

def test_imports():
    """Test import dei moduli base"""
    print("📦 Test import moduli...")
    
    try:
        import torch
        import torchaudio
        print(f"  ✅ PyTorch {torch.__version__}")
        print(f"  ✅ TorchAudio {torchaudio.__version__}")
        
        from csm.generator import load_csm_1b
        print("  ✅ CSM generator")
        
        return True
    except ImportError as e:
        print(f"  ❌ Import failed: {e}")
        return False

def test_device():
    """Test device disponibile"""
    print("\n🖥️  Test device...")
    
    try:
        import torch
        
        # Device detection esatto come documentazione ufficiale
        if torch.backends.mps.is_available():
            device = "mps"
            print("  🍎 Apple Silicon MPS")
        elif torch.cuda.is_available():
            device = "cuda"
            gpu_name = torch.cuda.get_device_name(0)
            print(f"  🚀 CUDA GPU: {gpu_name}")
        else:
            device = "cpu"
            print("  ⚠️  CPU only (più lento)")
        
        return device
    except Exception as e:
        print(f"  ❌ Device detection failed: {e}")
        return "cpu"

def test_csm_generation():
    """Test generazione audio CSM - ESATTO come documentazione"""
    print("\n🎵 CSM Test Audio Generation")
    print("=" * 30)
    
    try:
        # Import esatto dalla documentazione
        from csm.generator import load_csm_1b
        import torchaudio
        import torch
        
        # Device detection esatto come esempio ufficiale
        if torch.backends.mps.is_available():
            device = "mps"
        elif torch.cuda.is_available():
            device = "cuda"
        else:
            device = "cpu"
        
        print(f"Device: {device}")
        
        # Caricamento modello
        print("🚀 Caricamento CSM-1B...")
        start_time = time.time()
        generator = load_csm_1b(device=device)
        load_time = time.time() - start_time
        
        print(f"📦 Modelli caricati in {load_time:.1f}s")
        print("✅ Modello CSM caricato")
        
        # Generazione audio - ESATTO come esempio documentazione
        test_text = "Hello from Sesame."
        print(f"🎯 Generazione audio per: \"{test_text}\"")
        
        start_time = time.time()
        audio = generator.generate(
            text=test_text,
            speaker=0,
            context=[],
            max_audio_length_ms=10_000,
        )
        generation_time = time.time() - start_time
        
        # Salvataggio - ESATTO come documentazione
        output_file = "test_output.wav"
        torchaudio.save(output_file, audio.unsqueeze(0).cpu(), generator.sample_rate)
        
        # Info audio
        duration = audio.shape[0] / generator.sample_rate
        print(f"✅ Audio generato: {output_file}")
        print(f"   Sample rate: {generator.sample_rate}Hz")
        print(f"   Durata: {duration:.1f} secondi")
        print(f"   Tempo generazione: {generation_time:.1f}s")
        
        return True
        
    except Exception as e:
        print(f"❌ Errore generazione CSM: {e}")
        print(f"   Tipo errore: {type(e).__name__}")
        return False

def test_italian_text():
    """Test con testo italiano (opzionale)"""
    print("\n🇮🇹 Test testo italiano...")
    
    try:
        from csm.generator import load_csm_1b
        import torchaudio
        import torch
        
        # Device
        if torch.backends.mps.is_available():
            device = "mps"
        elif torch.cuda.is_available():
            device = "cuda" 
        else:
            device = "cpu"
        
        # Carica se non già caricato
        print("🚀 Caricamento modello per test italiano...")
        generator = load_csm_1b(device=device)
        
        # Test italiano
        italian_text = "Ciao, questo è un test in italiano."
        print(f"🎯 Testo italiano: \"{italian_text}\"")
        
        audio = generator.generate(
            text=italian_text,
            speaker=1,  # Speaker diverso per varietà
            context=[],
            max_audio_length_ms=12_000,  # Più tempo per italiano
        )
        
        output_file = "test_italian.wav" 
        torchaudio.save(output_file, audio.unsqueeze(0).cpu(), generator.sample_rate)
        
        duration = audio.shape[0] / generator.sample_rate
        print(f"✅ Audio italiano: {output_file}")
        print(f"   Durata: {duration:.1f} secondi")
        
        return True
        
    except Exception as e:
        print(f"⚠️  Test italiano fallito: {e}")
        print("   (Normale, CSM è ottimizzato per inglese)")
        return False

def main():
    """Test principale"""
    print("🎵 CSM (Sesame) - Test Base Audio Generation")
    print("=" * 50)
    print("Seguendo esattamente la documentazione ufficiale")
    print("Repository: https://github.com/SesameAILabs/csm")
    print()
    
    # Test step by step
    tests_passed = 0
    total_tests = 3
    
    # 1. Test import
    if test_imports():
        tests_passed += 1
    else:
        print("\n❌ Import falliti - controlla installazione")
        sys.exit(1)
    
    # 2. Test device
    device = test_device()
    if device:
        tests_passed += 1
    
    # 3. Test generazione base
    if test_csm_generation():
        tests_passed += 1
    else:
        print("\n❌ Generazione CSM fallita")
        sys.exit(1)
    
    # 4. Test opzionale italiano
    print("\n" + "-" * 30)
    print("Test opzionale italiano:")
    test_italian_text()
    
    # Risultato finale
    print("\n" + "=" * 50)
    print("🏁 RISULTATO FINALE")
    print("=" * 50)
    
    if tests_passed >= 3:
        print("🎉 CSM funziona correttamente!")
        print(f"✅ {tests_passed}/{total_tests} test superati")
        print()
        print("📁 File generati:")
        if os.path.exists("test_output.wav"):
            print("   📄 test_output.wav - Audio base")
        if os.path.exists("test_italian.wav"):
            print("   📄 test_italian.wav - Audio italiano")
        print()
        print("🔄 Prossimi passi:")
        print("   1. Riproduci i file audio per verificare qualità")
        print("   2. Se tutto OK, procedi con integrazione Ollama")
    else:
        print("❌ CSM non funziona correttamente")
        print(f"   {tests_passed}/{total_tests} test superati")
        print("🔧 Controlla README_CSM_CLEAN.md per risoluzione problemi")

if __name__ == "__main__":
    main()