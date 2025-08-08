#!/usr/bin/env python3
"""
Sistema Conversazione Semplificato
Llama3.2:3b (Ollama) + CSM-1B (Sesame) per italiano

USARE SOLO DOPO che test_csm_basic.py funziona al 100%!
"""

import os
import sys
import time
import requests
from typing import Optional

def check_csm_available():
    """Verifica che CSM sia disponibile prima di procedere"""
    try:
        from csm.generator import load_csm_1b
        import torch
        import torchaudio
        return True
    except ImportError as e:
        print(f"❌ CSM non disponibile: {e}")
        print("💡 Prima esegui e risolvi: python test_csm_basic.py")
        return False

class OllamaSimpleClient:
    """Client semplificato per Ollama"""
    
    def __init__(self, model: str = "llama3.2:3b", host: str = "localhost", port: int = 11434):
        self.model = model
        self.base_url = f"http://{host}:{port}"
        
        print(f"🦙 Connessione a Ollama...")
        if not self._check_connection():
            raise ConnectionError("Ollama non disponibile! Avvia con: ollama serve")
        print(f"✅ Ollama connesso: {model}")
    
    def _check_connection(self) -> bool:
        """Verifica Ollama disponibile"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                
                if self.model in model_names:
                    return True
                else:
                    print(f"❌ Modello {self.model} non trovato")
                    print(f"   Installa: ollama pull {self.model}")
                    return False
            return False
        except Exception:
            return False
    
    def generate_text(self, prompt: str, max_tokens: int = 100) -> Optional[str]:
        """Genera testo con Llama"""
        try:
            # Prompt system per risposte brevi italiane
            system_prompt = """Sei un assistente italiano cordiale. Rispondi in italiano con frasi brevi e naturali (max 1-2 frasi). Evita elenchi o formattazione complessa."""
            
            full_prompt = f"{system_prompt}\n\nUtente: {prompt}\nAssistente:"
            
            payload = {
                "model": self.model,
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "num_predict": max_tokens,
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "stop": ["Utente:", "\nUtente:"]
                }
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                text = result.get("response", "").strip()
                
                # Pulizia risposta
                if text.startswith("Assistente:"):
                    text = text[11:].strip()
                
                # Limita a 2 frasi per TTS
                sentences = text.split('. ')
                if len(sentences) > 2:
                    text = '. '.join(sentences[:2]) + '.'
                
                return text
            else:
                return None
                
        except Exception as e:
            print(f"❌ Errore Ollama: {e}")
            return None

class CSMSimpleGenerator:
    """Wrapper semplificato per CSM"""
    
    def __init__(self):
        self.generator = None
        self.device = None
        self.sample_rate = None
    
    def load_model(self):
        """Carica modello CSM"""
        try:
            from csm.generator import load_csm_1b
            import torch
            
            # Device detection
            if torch.cuda.is_available():
                self.device = "cuda"
                print(f"🚀 GPU: {torch.cuda.get_device_name(0)}")
            else:
                self.device = "cpu"
                print("⚠️  Usando CPU (più lento)")
            
            print("📦 Caricamento CSM-1B...")
            self.generator = load_csm_1b(device=self.device)
            self.sample_rate = self.generator.sample_rate
            
            print("✅ CSM caricato")
            
        except Exception as e:
            print(f"❌ Errore caricamento CSM: {e}")
            raise
    
    def generate_audio(self, text: str, output_file: str, speaker: int = 1) -> bool:
        """Genera audio da testo"""
        try:
            if not self.generator:
                self.load_model()
            
            import torchaudio
            
            audio = self.generator.generate(
                text=text,
                speaker=speaker,
                context=[],
                max_audio_length_ms=15000,  # Più tempo per italiano
            )
            
            # Salva audio
            torchaudio.save(output_file, audio.unsqueeze(0).cpu(), self.sample_rate)
            
            duration = audio.shape[0] / self.sample_rate
            print(f"🎵 Audio generato: {output_file} ({duration:.1f}s)")
            
            return True
            
        except Exception as e:
            print(f"❌ Errore generazione audio: {e}")
            return False

class ConversazioneSimple:
    """Sistema conversazione semplificato"""
    
    def __init__(self):
        print("🇮🇹 Sistema Conversazione Italiana Semplificato")
        print("=" * 50)
        
        # Controlla CSM disponibile
        if not check_csm_available():
            sys.exit(1)
        
        # Inizializza componenti
        try:
            self.ollama = OllamaSimpleClient()
            self.csm = CSMSimpleGenerator()
            
            # Directory output
            self.output_dir = "conversazione_output"
            os.makedirs(self.output_dir, exist_ok=True)
            self.conversation_count = 0
            
            print("✅ Sistema inizializzato")
            
        except Exception as e:
            print(f"❌ Errore inizializzazione: {e}")
            sys.exit(1)
    
    def process_message(self, user_input: str) -> dict:
        """Processa un messaggio utente"""
        result = {
            "user_input": user_input,
            "llama_response": None,
            "audio_file": None,
            "success": False,
            "error": None
        }
        
        try:
            # 1. Genera testo con Llama
            print("🧠 Generando risposta...")
            llama_response = self.ollama.generate_text(user_input)
            
            if not llama_response:
                result["error"] = "Nessuna risposta da Llama"
                return result
            
            result["llama_response"] = llama_response
            print(f"💬 Risposta: {llama_response}")
            
            # 2. Genera audio con CSM
            self.conversation_count += 1
            audio_file = f"{self.output_dir}/conversazione_{self.conversation_count:03d}.wav"
            
            print("🎵 Generando audio...")
            if self.csm.generate_audio(llama_response, audio_file):
                result["audio_file"] = audio_file
                result["success"] = True
            else:
                result["error"] = "Errore generazione audio"
            
            return result
            
        except Exception as e:
            result["error"] = str(e)
            return result
    
    def run_interactive(self):
        """Modalità conversazione interattiva"""
        print("\n💬 Modalità Conversazione Interattiva")
        print("-" * 40)
        print("Scrivi i tuoi messaggi (digita 'exit' per uscire)")
        print()
        
        while True:
            try:
                # Input utente
                user_input = input("Tu: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit', 'esci']:
                    break
                
                # Processa messaggio
                result = self.process_message(user_input)
                
                if result["success"]:
                    print(f"🤖 Assistente: {result['llama_response']}")
                    print(f"🎵 Audio: {result['audio_file']}")
                else:
                    print(f"❌ Errore: {result['error']}")
                
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Uscita...")
                break
            except Exception as e:
                print(f"❌ Errore: {e}")
        
        print(f"\n📊 Conversazione terminata - {self.conversation_count} messaggi processati")
    
    def test_single_message(self, message: str):
        """Test con messaggio singolo"""
        print(f"\n🧪 Test messaggio singolo: '{message}'")
        print("-" * 50)
        
        result = self.process_message(message)
        
        if result["success"]:
            print("\n✅ Test completato con successo!")
            print(f"📝 Risposta: {result['llama_response']}")
            print(f"🎵 Audio: {result['audio_file']}")
        else:
            print(f"\n❌ Test fallito: {result['error']}")

def main():
    """Funzione principale"""
    print("🎵 CSM + Ollama - Sistema Conversazione")
    print("Prerequisito: test_csm_basic.py deve funzionare!")
    print()
    
    # Controllo argomenti
    if len(sys.argv) > 1:
        # Messaggio singolo
        message = " ".join(sys.argv[1:])
        sistema = ConversazioneSimple()
        sistema.test_single_message(message)
    else:
        # Menu interattivo
        print("Scegli modalità:")
        print("1. Conversazione interattiva")
        print("2. Test messaggio singolo")
        
        choice = input("Opzione (1-2, default=1): ").strip() or "1"
        
        if choice == "1":
            sistema = ConversazioneSimple()
            sistema.run_interactive()
        elif choice == "2":
            test_msg = input("Messaggio di test: ").strip() or "Ciao, come stai?"
            sistema = ConversazioneSimple()
            sistema.test_single_message(test_msg)
        else:
            print("Opzione non valida")

if __name__ == "__main__":
    # Imposta variabile ambiente per CSM
    os.environ['NO_TORCH_COMPILE'] = '1'
    
    main()