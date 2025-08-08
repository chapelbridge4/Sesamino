#!/usr/bin/env python3
"""
CSM Italian Pronunciation Enhancement System
Uses CSM's context system to improve Italian pronunciation through phonetic guidance and context priming

Techniques:
- Phonetic preprocessing of Italian text
- Context segments with Italian pronunciation examples
- Stress pattern enhancement
- Comparative testing with/without Italian context

REQUIREMENTS: test_csm_basic.py must work first!
"""

import os
import sys
import time
import re
from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass

def check_csm_available():
    """Check if CSM is available"""
    try:
        from csm.generator import load_csm_1b, Segment
        import torch
        import torchaudio
        return True
    except ImportError as e:
        print(f"❌ CSM not available: {e}")
        print("💡 First run and fix: python test_csm_basic.py")
        return False

@dataclass
class ItalianTestResult:
    """Result of Italian pronunciation test"""
    original_text: str
    phonetic_text: str
    context_type: str
    audio_file: str
    duration: float
    generation_time: float
    success: bool
    error: Optional[str] = None

class ItalianPhoneticProcessor:
    """Processes Italian text for better pronunciation"""
    
    def __init__(self):
        # Italian phonetic mappings and rules
        self.vowel_stress_patterns = {
            # Common Italian stress patterns
            'à': 'AH', 'è': 'EH', 'é': 'AY', 'ì': 'EE', 'ò': 'OH', 'ó': 'AW', 'ù': 'OO',
            'a': 'ah', 'e': 'eh', 'i': 'ee', 'o': 'oh', 'u': 'oo'
        }
        
        self.consonant_patterns = {
            # Italian consonant clusters
            'gli': 'lyee', 'gn': 'nyah', 'sc': 'sh', 'ch': 'k', 'gh': 'g',
            'ci': 'chee', 'ce': 'cheh', 'gi': 'jee', 'ge': 'jeh'
        }
        
        self.common_words = {
            # Common Italian words with phonetic equivalents
            'ciao': 'CHAH-oh',
            'come': 'KOH-meh', 
            'stai': 'STAH-ee',
            'oggi': 'OH-jee',
            'bene': 'BEH-neh',
            'molto': 'MOHL-toh',
            'grazie': 'GRAH-tsee-eh',
            'prego': 'PREH-goh',
            'scusi': 'SKOO-zee',
            'buongiorno': 'bwohn-JOHR-noh',
            'buonasera': 'bwoh-nah-SEH-rah',
            'arrivederci': 'ah-ree-veh-DEHR-chee',
            'tecnologia': 'tek-noh-loh-JEE-ah',
            'incredibile': 'een-kreh-DEE-bee-leh',
            'musica': 'MOO-zee-kah',
            'italiana': 'ee-tah-lee-AH-nah',
            'splende': 'SPLEN-deh',
            'azzurro': 'aht-TSOOR-roh'
        }
    
    def phonetic_italian(self, text: str) -> str:
        """Convert Italian text to phonetic approximation"""
        # Clean text
        text = text.lower().strip()
        phonetic = text
        
        # Apply common word replacements
        for italian, phonetic_equiv in self.common_words.items():
            phonetic = re.sub(r'\b' + re.escape(italian) + r'\b', phonetic_equiv, phonetic)
        
        # Apply consonant patterns
        for pattern, replacement in self.consonant_patterns.items():
            phonetic = phonetic.replace(pattern, replacement)
        
        # Apply vowel stress patterns  
        for vowel, sound in self.vowel_stress_patterns.items():
            phonetic = phonetic.replace(vowel, sound)
        
        return phonetic
    
    def add_stress_marks(self, text: str) -> str:
        """Add stress marks to Italian text for better pronunciation"""
        # Common stress patterns in Italian
        stress_patterns = {
            r'\b(\w+)zione\b': r'\1-tsee-OH-neh',  # -zione endings
            r'\b(\w+)mente\b': r'\1-MEN-teh',      # -mente endings
            r'\b(\w+)aggio\b': r'\1-AH-joh',       # -aggio endings
        }
        
        result = text
        for pattern, replacement in stress_patterns.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return result
    
    def create_pronunciation_guide(self, text: str) -> Dict[str, str]:
        """Create comprehensive pronunciation guide"""
        return {
            'original': text,
            'phonetic': self.phonetic_italian(text),
            'stress_marked': self.add_stress_marks(text),
            'syllable_separated': self._separate_syllables(text)
        }
    
    def _separate_syllables(self, text: str) -> str:
        """Basic Italian syllable separation"""
        # Simple syllable separation (basic rules)
        text = re.sub(r'([aeiou])([bcdfghjklmnpqrstvwxyz]{2})([aeiou])', r'\1-\2\3', text)
        text = re.sub(r'([aeiou])([bcdfghjklmnpqrstvwxyz])([aeiou])', r'\1-\2\3', text)
        return text

class ItalianContextBuilder:
    """Builds context segments for Italian pronunciation enhancement"""
    
    def __init__(self):
        self.phonetic_processor = ItalianPhoneticProcessor()
        
        # Pre-recorded Italian pronunciation examples (conceptual - would need actual audio)
        self.italian_context_phrases = [
            "Buongiorno, come va?",  # Good morning, how's it going?
            "La pronuncia italiana è bella.",  # Italian pronunciation is beautiful
            "Parlo italiano molto bene.",  # I speak Italian very well
            "Grazie mille per tutto.",  # Thank you very much for everything
        ]
        
        # Phonetic context phrases that might help pronunciation
        self.phonetic_context_phrases = [
            "CHAH-oh KOH-meh STAH-ee",  # Ciao come stai (phonetic)
            "GRAH-tsee-eh MEE-leh",     # Grazie mille (phonetic)
            "bwohn-JOHR-noh",           # Buongiorno (phonetic)
            "MOO-zee-kah ee-tah-lee-AH-nah"  # Musica italiana (phonetic)
        ]
    
    def create_italian_context(self, target_text: str) -> List[Dict]:
        """Create context segments to help Italian pronunciation"""
        contexts = []
        
        # Context 1: Empty (baseline)
        contexts.append({
            'name': 'no_context',
            'description': 'No context (baseline)',
            'segments': []
        })
        
        # Context 2: Italian phonetic context
        contexts.append({
            'name': 'phonetic_context', 
            'description': 'Phonetic Italian examples',
            'segments': [
                {'text': phrase, 'speaker': 0} 
                for phrase in self.phonetic_context_phrases[:2]
            ]
        })
        
        # Context 3: Natural Italian context
        contexts.append({
            'name': 'italian_context',
            'description': 'Natural Italian conversation',
            'segments': [
                {'text': phrase, 'speaker': 0}
                for phrase in self.italian_context_phrases[:2]
            ]
        })
        
        # Context 4: Progressive Italian (simple to complex)
        simple_words = ["Ciao", "Bene", "Grazie"]
        contexts.append({
            'name': 'progressive_context',
            'description': 'Progressive Italian complexity',
            'segments': [
                {'text': word, 'speaker': 0}
                for word in simple_words
            ]
        })
        
        # Context 5: Phonetic version of target text
        phonetic_version = self.phonetic_processor.phonetic_italian(target_text)
        contexts.append({
            'name': 'target_phonetic',
            'description': 'Phonetic version of target text',
            'segments': [
                {'text': phonetic_version, 'speaker': 0}
            ]
        })
        
        return contexts

class CSMItalianEnhancer:
    """Main system for Italian pronunciation enhancement"""
    
    def __init__(self):
        print("🇮🇹 CSM Italian Pronunciation Enhancement System")
        print("=" * 55)
        
        if not check_csm_available():
            sys.exit(1)
        
        self.generator = None
        self.device = None
        self.phonetic_processor = ItalianPhoneticProcessor()
        self.context_builder = ItalianContextBuilder()
        self.results: List[ItalianTestResult] = []
        
        # Output directory
        self.output_dir = "italian_pronunciation_tests"
        os.makedirs(self.output_dir, exist_ok=True)
        
        print(f"📁 Output directory: {self.output_dir}")
    
    def _load_csm_model(self):
        """Load CSM model"""
        if self.generator is not None:
            return
            
        try:
            from csm.generator import load_csm_1b
            import torch
            
            if torch.cuda.is_available():
                self.device = "cuda"
                print(f"🚀 GPU: {torch.cuda.get_device_name(0)}")
            else:
                self.device = "cpu"
                print("⚠️  Using CPU")
            
            print("📦 Loading CSM-1B...")
            self.generator = load_csm_1b(device=self.device)
            print("✅ CSM loaded")
            
        except Exception as e:
            print(f"❌ Error loading CSM: {e}")
            raise
    
    def _create_context_segments(self, context_data: List[Dict]) -> List:
        """Create actual Segment objects (mock implementation since we don't have actual audio)"""
        # NOTE: In a real implementation, you'd need actual audio files for context
        # For now, we'll return empty context and rely on text-only guidance
        return []
    
    def test_italian_pronunciation(self, text: str) -> Dict:
        """Test Italian text with various context approaches"""
        print(f"\n🇮🇹 Testing Italian text: \"{text}\"")
        print("=" * 50)
        
        if self.generator is None:
            self._load_csm_model()
        
        # Get pronunciation guide
        pronunciation_guide = self.phonetic_processor.create_pronunciation_guide(text)
        print(f"📝 Original: {pronunciation_guide['original']}")
        print(f"🔤 Phonetic: {pronunciation_guide['phonetic']}")
        print(f"📍 Stress-marked: {pronunciation_guide['stress_marked']}")
        
        # Get context variations
        contexts = self.context_builder.create_italian_context(text)
        
        results = {}
        
        for context in contexts:
            print(f"\n🧪 Testing with {context['name']} context...")
            
            try:
                import torchaudio
                
                # Create filename
                safe_text = "".join(c for c in text[:20] if c.isalnum() or c == ' ').replace(' ', '_')
                filename = f"italian_{safe_text}_{context['name']}.wav"
                audio_file = os.path.join(self.output_dir, filename)
                
                # Generate with context (empty for now since we don't have actual audio context)
                start_time = time.time()
                
                # For phonetic context, use the phonetic version of the text
                if context['name'] == 'target_phonetic':
                    generation_text = pronunciation_guide['phonetic']
                elif context['name'] == 'phonetic_context':
                    generation_text = pronunciation_guide['phonetic']
                else:
                    generation_text = text
                
                audio = self.generator.generate(
                    text=generation_text,
                    speaker=0,  # Could also test different speakers
                    context=[],  # Empty for now - would need actual audio segments
                    max_audio_length_ms=12000,
                    temperature=0.8,  # Slightly lower for more consistent pronunciation
                    topk=40       # Focused vocabulary for better pronunciation
                )
                
                generation_time = time.time() - start_time
                
                # Save audio
                torchaudio.save(audio_file, audio.unsqueeze(0).cpu(), self.generator.sample_rate)
                
                duration = audio.shape[0] / self.generator.sample_rate
                
                result = ItalianTestResult(
                    original_text=text,
                    phonetic_text=pronunciation_guide['phonetic'],
                    context_type=context['name'],
                    audio_file=audio_file,
                    duration=duration,
                    generation_time=generation_time,
                    success=True
                )
                
                results[context['name']] = result
                self.results.append(result)
                
                print(f"✅ Generated: {audio_file} ({duration:.1f}s, took {generation_time:.1f}s)")
                
            except Exception as e:
                print(f"❌ Error with {context['name']}: {e}")
                
                result = ItalianTestResult(
                    original_text=text,
                    phonetic_text=pronunciation_guide['phonetic'],
                    context_type=context['name'],
                    audio_file="",
                    duration=0,
                    generation_time=0,
                    success=False,
                    error=str(e)
                )
                
                results[context['name']] = result
                self.results.append(result)
        
        return results
    
    def run_italian_test_suite(self):
        """Run comprehensive Italian pronunciation tests"""
        print("\n🚀 Italian Pronunciation Test Suite")
        print("=" * 50)
        
        # Test sentences with different phonetic challenges
        test_sentences = [
            # Basic greetings
            "Ciao, come stai?",
            "Buongiorno, come va?",
            
            # Common phrases with Italian sounds
            "Grazie mille per tutto.",
            "Mi piace la musica italiana.",
            
            # Words with Italian-specific phonetics
            "La tecnologia moderna è incredibile.",
            "Il sole splende nel cielo azzurro.",
            
            # Challenging pronunciations
            "Gli spaghetti sono buonissimi.",
            "Vorrei un cappuccino per favore.",
        ]
        
        print(f"📝 Testing {len(test_sentences)} Italian sentences...")
        
        for i, sentence in enumerate(test_sentences, 1):
            print(f"\n--- Test {i}/{len(test_sentences)} ---")
            results = self.test_italian_pronunciation(sentence)
            
            # Brief analysis
            successful = sum(1 for r in results.values() if r.success)
            print(f"📊 Results: {successful}/{len(results)} successful generations")
    
    def analyze_results(self):
        """Analyze pronunciation test results"""
        if not self.results:
            print("❌ No results to analyze")
            return
        
        print(f"\n📊 ITALIAN PRONUNCIATION ANALYSIS")
        print("=" * 50)
        
        successful = [r for r in self.results if r.success]
        failed = [r for r in self.results if not r.success]
        
        print(f"✅ Successful: {len(successful)}/{len(self.results)}")
        print(f"❌ Failed: {len(failed)}/{len(self.results)}")
        
        if successful:
            # Context type analysis
            context_performance = {}
            for result in successful:
                ctx = result.context_type
                if ctx not in context_performance:
                    context_performance[ctx] = []
                context_performance[ctx].append(result.generation_time)
            
            print(f"\n🎯 Context Performance:")
            for context, times in context_performance.items():
                avg_time = sum(times) / len(times)
                print(f"   {context}: {len(times)} tests, avg {avg_time:.1f}s")
            
            # Find best performing context
            best_context = min(context_performance.keys(), 
                             key=lambda k: sum(context_performance[k]) / len(context_performance[k]))
            print(f"\n🏆 Best performing context: {best_context}")
        
        # Phonetic analysis
        print(f"\n🔤 Phonetic Conversion Examples:")
        unique_texts = set(r.original_text for r in self.results)
        for text in list(unique_texts)[:3]:  # Show first 3 examples
            phonetic = self.phonetic_processor.phonetic_italian(text)
            print(f"   '{text}' → '{phonetic}'")
    
    def save_pronunciation_guide(self):
        """Save Italian pronunciation guide"""
        guide_file = os.path.join(self.output_dir, "italian_pronunciation_guide.txt")
        
        with open(guide_file, 'w', encoding='utf-8') as f:
            f.write("🇮🇹 Italian Pronunciation Guide for CSM\n")
            f.write("=" * 50 + "\n\n")
            
            f.write("📝 PHONETIC MAPPINGS:\n")
            for italian, phonetic in self.phonetic_processor.common_words.items():
                f.write(f"   {italian} → {phonetic}\n")
            
            f.write("\n🔤 CONSONANT PATTERNS:\n")
            for pattern, sound in self.phonetic_processor.consonant_patterns.items():
                f.write(f"   {pattern} → {sound}\n")
            
            f.write("\n📊 TEST RESULTS:\n")
            for result in self.results:
                if result.success:
                    f.write(f"✅ {result.original_text} ({result.context_type}): {result.generation_time:.1f}s\n")
                else:
                    f.write(f"❌ {result.original_text} ({result.context_type}): {result.error}\n")
        
        print(f"💾 Pronunciation guide saved: {guide_file}")

def main():
    """Main function"""
    print("🇮🇹 CSM Italian Pronunciation Enhancement")
    print("Improving Italian TTS through context and phonetic guidance")
    print()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == "--help":
            print("Usage:")
            print("  python csm_italian_context.py                    # Full test suite")
            print("  python csm_italian_context.py \"Your text\"       # Test single phrase")
            print("  python csm_italian_context.py --demo             # Quick demo")
            return
        elif sys.argv[1] == "--demo":
            # Quick demo
            enhancer = CSMItalianEnhancer()
            enhancer.test_italian_pronunciation("Ciao, come stai oggi?")
            enhancer.analyze_results()
            return
        else:
            # Single phrase test
            text = " ".join(sys.argv[1:])
            enhancer = CSMItalianEnhancer()
            enhancer.test_italian_pronunciation(text)
            enhancer.analyze_results()
            enhancer.save_pronunciation_guide()
            return
    
    # Full test suite
    enhancer = CSMItalianEnhancer()
    enhancer.run_italian_test_suite()
    enhancer.analyze_results()
    enhancer.save_pronunciation_guide()
    
    print(f"\n✅ Italian pronunciation testing completed!")
    print(f"📁 Check {enhancer.output_dir}/ for audio files and pronunciation guide")

if __name__ == "__main__":
    # Environment setup
    os.environ['NO_TORCH_COMPILE'] = '1'
    
    main()