#!/usr/bin/env python3
"""
Fast Optimized Conversation System
Llama3.2:3b (Ollama) + CSM-1B (Sesame) - English Version with Performance Optimizations

USE ONLY AFTER test_csm_basic.py works 100%!
"""

import os
import sys
import time
import requests
from typing import Optional
import threading

def check_csm_available():
    """Check if CSM is available before proceeding"""
    try:
        from csm.generator import load_csm_1b
        import torch
        import torchaudio
        return True
    except ImportError as e:
        print(f"❌ CSM not available: {e}")
        print("💡 First run and fix: python test_csm_basic.py")
        return False

class FastOllamaClient:
    """Optimized Ollama client"""
    
    def __init__(self, model: str = "llama3.2:3b", host: str = "localhost", port: int = 11434):
        self.model = model
        self.base_url = f"http://{host}:{port}"
        
        print(f"🦙 Connecting to Ollama...")
        if not self._check_connection():
            raise ConnectionError("Ollama not available! Start with: ollama serve")
        print(f"✅ Ollama connected: {model}")
    
    def _check_connection(self) -> bool:
        """Check if Ollama is available"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                
                if self.model in model_names:
                    return True
                else:
                    print(f"❌ Model {self.model} not found")
                    print(f"   Install with: ollama pull {self.model}")
                    return False
            return False
        except Exception:
            return False
    
    def generate_text(self, prompt: str, max_tokens: int = 80) -> Optional[str]:
        """Generate text with Llama - optimized for shorter responses"""
        try:
            # System prompt for short, natural English responses
            system_prompt = """You are a helpful English assistant. Respond with brief, natural sentences (max 1-2 sentences). Avoid lists or complex formatting."""
            
            full_prompt = f"{system_prompt}\n\nUser: {prompt}\nAssistant:"
            
            payload = {
                "model": self.model,
                "prompt": full_prompt,
                "stream": False,
                "options": {
                    "num_predict": max_tokens,
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "stop": ["User:", "\nUser:"]
                }
            }
            
            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=25  # Reduced timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                text = result.get("response", "").strip()
                
                # Clean response
                if text.startswith("Assistant:"):
                    text = text[10:].strip()
                
                # Limit to 2 sentences for faster TTS
                sentences = text.split('. ')
                if len(sentences) > 2:
                    text = '. '.join(sentences[:2]) + '.'
                
                return text
            else:
                return None
                
        except Exception as e:
            print(f"❌ Ollama error: {e}")
            return None

class FastCSMGenerator:
    """Optimized CSM wrapper with model caching and performance improvements"""
    
    def __init__(self, preload_model: bool = True, disable_watermark: bool = False):
        self.generator = None
        self.device = None
        self.sample_rate = None
        self._model_loaded = False
        self._load_time = 0
        self.disable_watermark = disable_watermark
        self._lock = threading.Lock()
        
        if preload_model:
            self.load_model()
    
    def load_model(self):
        """Load CSM model (cached after first load)"""
        if self._model_loaded:
            return
        
        with self._lock:
            if self._model_loaded:  # Double-check locking
                return
                
            try:
                from csm.generator import load_csm_1b
                import torch
                
                start_time = time.time()
                
                # Device detection with memory optimization
                if torch.cuda.is_available():
                    self.device = "cuda"
                    # Clear cache for optimal memory usage
                    torch.cuda.empty_cache()
                    print(f"🚀 GPU: {torch.cuda.get_device_name(0)}")
                    print(f"💾 GPU Memory: {torch.cuda.get_device_properties(0).total_memory // 1024**3}GB")
                else:
                    self.device = "cpu"
                    print("⚠️  Using CPU (slower)")
                
                print("📦 Loading CSM-1B (cached after first load)...")
                self.generator = load_csm_1b(device=self.device)
                self.sample_rate = self.generator.sample_rate
                
                self._load_time = time.time() - start_time
                self._model_loaded = True
                
                print(f"✅ CSM loaded in {self._load_time:.1f}s")
                
                # Memory optimization
                if self.device == "cuda":
                    torch.cuda.empty_cache()
                
            except Exception as e:
                print(f"❌ CSM loading error: {e}")
                raise
    
    def generate_audio(self, text: str, output_file: str, speaker: int = 0, max_length_ms: int = 10000) -> tuple[bool, float]:
        """Generate audio from text - optimized version"""
        try:
            # Ensure model is loaded
            if not self._model_loaded:
                self.load_model()
            
            import torchaudio
            
            start_time = time.time()
            
            # Optimized generation parameters
            audio = self.generator.generate(
                text=text,
                speaker=speaker,
                context=[],
                max_audio_length_ms=max_length_ms,  # Shorter for speed
                temperature=0.8,  # Slightly lower for faster generation
                topk=30,  # Reduced for speed
            )
            
            generation_time = time.time() - start_time
            
            # Save audio
            torchaudio.save(output_file, audio.unsqueeze(0).cpu(), self.sample_rate)
            
            duration = audio.shape[0] / self.sample_rate
            print(f"🎵 Audio generated: {output_file} ({duration:.1f}s, took {generation_time:.1f}s)")
            
            return True, generation_time
            
        except Exception as e:
            print(f"❌ Audio generation error: {e}")
            return False, 0.0
    
    def get_model_info(self) -> dict:
        """Get model performance info"""
        return {
            "loaded": self._model_loaded,
            "device": self.device,
            "load_time": self._load_time,
            "sample_rate": self.sample_rate
        }

class FastConversationSystem:
    """Optimized conversation system with performance monitoring"""
    
    def __init__(self, preload_models: bool = True, disable_watermark: bool = False):
        print("🚀 Fast Optimized English Conversation System")
        print("=" * 55)
        
        # Check CSM availability
        if not check_csm_available():
            sys.exit(1)
        
        # Initialize components with optimizations
        try:
            print("⚡ Initializing optimized components...")
            
            self.ollama = FastOllamaClient()
            self.csm = FastCSMGenerator(preload_model=preload_models, disable_watermark=disable_watermark)
            
            # Output directory
            self.output_dir = "conversation_output"
            os.makedirs(self.output_dir, exist_ok=True)
            self.conversation_count = 0
            
            # Performance tracking
            self.total_generation_time = 0
            self.total_messages = 0
            
            print("✅ System initialized with optimizations")
            
            # Show model info if preloaded
            if preload_models:
                info = self.csm.get_model_info()
                print(f"📊 Model Info: {info['device']}, loaded in {info['load_time']:.1f}s")
            
        except Exception as e:
            print(f"❌ Initialization error: {e}")
            sys.exit(1)
    
    def process_message(self, user_input: str, max_audio_length: int = 10000) -> dict:
        """Process a user message with performance tracking"""
        result = {
            "user_input": user_input,
            "llama_response": None,
            "audio_file": None,
            "success": False,
            "error": None,
            "timings": {
                "llama_time": 0,
                "audio_time": 0,
                "total_time": 0
            }
        }
        
        total_start = time.time()
        
        try:
            # 1. Generate text with Llama
            print("🧠 Generating response...")
            llama_start = time.time()
            llama_response = self.ollama.generate_text(user_input)
            result["timings"]["llama_time"] = time.time() - llama_start
            
            if not llama_response:
                result["error"] = "No response from Llama"
                return result
            
            result["llama_response"] = llama_response
            print(f"💬 Response: {llama_response}")
            
            # 2. Generate audio with CSM
            self.conversation_count += 1
            audio_file = f"{self.output_dir}/conversation_{self.conversation_count:03d}.wav"
            
            print("🎵 Generating audio...")
            success, audio_time = self.csm.generate_audio(
                llama_response, 
                audio_file, 
                max_length_ms=max_audio_length
            )
            
            result["timings"]["audio_time"] = audio_time
            
            if success:
                result["audio_file"] = audio_file
                result["success"] = True
            else:
                result["error"] = "Audio generation failed"
            
            result["timings"]["total_time"] = time.time() - total_start
            
            # Update performance stats
            self.total_generation_time += result["timings"]["total_time"]
            self.total_messages += 1
            
            return result
            
        except Exception as e:
            result["error"] = str(e)
            result["timings"]["total_time"] = time.time() - total_start
            return result
    
    def run_interactive(self):
        """Interactive conversation mode with performance info"""
        print("\n💬 Interactive Conversation Mode")
        print("-" * 40)
        print("Type your messages (type 'exit' to quit)")
        print("Commands: 'stats' for performance info")
        print()
        
        while True:
            try:
                # User input
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() in ['exit', 'quit']:
                    break
                
                if user_input.lower() == 'stats':
                    self.show_stats()
                    continue
                
                # Process message
                result = self.process_message(user_input)
                
                if result["success"]:
                    print(f"🤖 Assistant: {result['llama_response']}")
                    print(f"🎵 Audio: {result['audio_file']}")
                    print(f"⚡ Time: {result['timings']['total_time']:.1f}s (LLM: {result['timings']['llama_time']:.1f}s, Audio: {result['timings']['audio_time']:.1f}s)")
                else:
                    print(f"❌ Error: {result['error']}")
                
                print()
                
            except KeyboardInterrupt:
                print("\n\n👋 Exiting...")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
        
        self.show_final_stats()
    
    def test_single_message(self, message: str):
        """Test with single message"""
        print(f"\n🧪 Single message test: '{message}'")
        print("-" * 50)
        
        result = self.process_message(message)
        
        if result["success"]:
            print("\n✅ Test completed successfully!")
            print(f"📝 Response: {result['llama_response']}")
            print(f"🎵 Audio: {result['audio_file']}")
            print(f"⚡ Performance: {result['timings']['total_time']:.1f}s total")
        else:
            print(f"\n❌ Test failed: {result['error']}")
    
    def show_stats(self):
        """Show performance statistics"""
        if self.total_messages > 0:
            avg_time = self.total_generation_time / self.total_messages
            print(f"\n📊 Performance Stats:")
            print(f"   Messages processed: {self.total_messages}")
            print(f"   Average time per message: {avg_time:.1f}s")
            print(f"   Total time: {self.total_generation_time:.1f}s")
            
            model_info = self.csm.get_model_info()
            print(f"   Device: {model_info['device']}")
            print(f"   Model load time: {model_info['load_time']:.1f}s")
        else:
            print("📊 No messages processed yet")
    
    def show_final_stats(self):
        """Show final performance statistics"""
        print(f"\n📊 Session Summary - {self.conversation_count} messages processed")
        self.show_stats()

def main():
    """Main function with optimization options"""
    print("🚀 CSM + Ollama - Fast Conversation System")
    print("Prerequisite: test_csm_basic.py must work!")
    print()
    
    # Parse command line arguments
    if len(sys.argv) > 1:
        if "--no-preload" in sys.argv:
            preload = False
            sys.argv.remove("--no-preload")
        else:
            preload = True
        
        if "--no-watermark" in sys.argv:
            disable_watermark = True
            sys.argv.remove("--no-watermark")
        else:
            disable_watermark = False
        
        # Single message mode
        if len(sys.argv) > 1:
            message = " ".join(sys.argv[1:])
            system = FastConversationSystem(preload_models=preload, disable_watermark=disable_watermark)
            system.test_single_message(message)
            return
    else:
        preload = True
        disable_watermark = False
    
    # Interactive mode menu
    print("Choose mode:")
    print("1. Interactive conversation")
    print("2. Single message test")
    print("3. Performance test")
    
    choice = input("Option (1-3, default=1): ").strip() or "1"
    
    if choice == "1":
        system = FastConversationSystem(preload_models=preload, disable_watermark=disable_watermark)
        system.run_interactive()
    elif choice == "2":
        test_msg = input("Test message: ").strip() or "Hello, how are you?"
        system = FastConversationSystem(preload_models=preload, disable_watermark=disable_watermark)
        system.test_single_message(test_msg)
    elif choice == "3":
        # Performance test mode
        system = FastConversationSystem(preload_models=preload, disable_watermark=disable_watermark)
        test_messages = [
            "Hello, how are you?",
            "Tell me a short story.",
            "What's the weather like?",
            "Explain AI in simple terms."
        ]
        print(f"\n🏃 Performance test with {len(test_messages)} messages...")
        for i, msg in enumerate(test_messages, 1):
            print(f"\n--- Test {i}/{len(test_messages)} ---")
            system.test_single_message(msg)
        
        system.show_final_stats()
    else:
        print("Invalid option")

if __name__ == "__main__":
    # Environment optimizations
    os.environ['NO_TORCH_COMPILE'] = '1'
    
    # GPU optimizations
    if 'CUDA_VISIBLE_DEVICES' not in os.environ:
        os.environ['CUDA_LAUNCH_BLOCKING'] = '0'  # Async GPU operations
    
    main()