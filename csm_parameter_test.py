#!/usr/bin/env python3
"""
CSM Parameter Testing System
Comprehensive testing of CSM parameters for optimal Italian and English speech generation

Tests various combinations of:
- temperature, topk, speaker, max_audio_length_ms
- Different sentences in Italian and English
- Performance analysis and recommendations

REQUIREMENTS: test_csm_basic.py must work first!
"""

import os
import sys
import time
import csv
import itertools
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
import json

@dataclass
class TestResult:
    """Result of a single parameter test"""
    language: str
    sentence: str
    temperature: float
    topk: int
    speaker: int
    max_length_ms: int
    audio_file: str
    duration: float
    generation_time: float
    file_size: int
    success: bool
    error: Optional[str] = None

class CSMParameterTester:
    """Comprehensive CSM parameter testing system"""
    
    def __init__(self):
        print("🧪 CSM Parameter Testing System")
        print("=" * 50)
        
        # Check CSM availability
        if not self._check_csm_available():
            sys.exit(1)
        
        # Test parameters to explore
        self.test_params = {
            'temperature': [0.5, 0.7, 0.9, 1.1],  # Lower = more focused, Higher = more creative
            'topk': [20, 30, 50, 100],             # Lower = more focused, Higher = more diverse
            'speaker': [0, 1],                      # Different voice characteristics  
            'max_length_ms': [8000, 12000, 15000]  # Audio length limits
        }
        
        # Test sentences
        self.test_sentences = {
            'italian': [
                "Ciao, come stai oggi?",
                "La tecnologia moderna è incredibile.",
                "Mi piace molto la musica italiana.",
                "Il sole splende nel cielo azzurro.",
                "Buongiorno, spero che tu stia bene."
            ],
            'english': [
                "Hello, how are you today?",
                "Modern technology is incredible.",
                "I really enjoy Italian music.",
                "The sun shines in the blue sky.", 
                "Good morning, I hope you are well."
            ]
        }
        
        # Results storage
        self.results: List[TestResult] = []
        self.output_dir = "test_results"
        os.makedirs(self.output_dir, exist_ok=True)
        
        # CSM generator (will be loaded once)
        self.generator = None
        self.device = None
        
        print(f"📁 Output directory: {self.output_dir}")
        print(f"🔢 Parameter combinations: {self._count_combinations()}")
        print(f"📝 Test sentences: {len(self.test_sentences['italian']) + len(self.test_sentences['english'])}")
    
    def _check_csm_available(self) -> bool:
        """Check if CSM is available"""
        try:
            from csm.generator import load_csm_1b
            import torch
            import torchaudio
            return True
        except ImportError as e:
            print(f"❌ CSM not available: {e}")
            print("💡 First run and fix: python test_csm_basic.py")
            return False
    
    def _count_combinations(self) -> int:
        """Count total parameter combinations"""
        combinations = 1
        for param_list in self.test_params.values():
            combinations *= len(param_list)
        return combinations * (len(self.test_sentences['italian']) + len(self.test_sentences['english']))
    
    def _load_csm_model(self):
        """Load CSM model once"""
        if self.generator is not None:
            return
            
        try:
            from csm.generator import load_csm_1b
            import torch
            
            # Device detection
            if torch.cuda.is_available():
                self.device = "cuda"
                print(f"🚀 GPU: {torch.cuda.get_device_name(0)}")
            else:
                self.device = "cpu"
                print("⚠️  Using CPU (slower)")
            
            print("📦 Loading CSM-1B model...")
            start_time = time.time()
            self.generator = load_csm_1b(device=self.device)
            load_time = time.time() - start_time
            
            print(f"✅ CSM loaded in {load_time:.1f}s")
            
        except Exception as e:
            print(f"❌ Error loading CSM: {e}")
            raise
    
    def _test_single_combination(
        self, 
        language: str, 
        sentence: str, 
        temperature: float, 
        topk: int, 
        speaker: int, 
        max_length_ms: int
    ) -> TestResult:
        """Test a single parameter combination"""
        
        # Generate filename
        safe_sentence = "".join(c for c in sentence[:20] if c.isalnum() or c == ' ').replace(' ', '_')
        filename = f"{language}_{safe_sentence}_t{temperature}_k{topk}_s{speaker}_l{max_length_ms}.wav"
        audio_file = os.path.join(self.output_dir, filename)
        
        result = TestResult(
            language=language,
            sentence=sentence,
            temperature=temperature,
            topk=topk,
            speaker=speaker,
            max_length_ms=max_length_ms,
            audio_file=audio_file,
            duration=0.0,
            generation_time=0.0,
            file_size=0,
            success=False
        )
        
        try:
            import torchaudio
            
            # Ensure model is loaded
            if self.generator is None:
                self._load_csm_model()
            
            # Generate audio
            start_time = time.time()
            audio = self.generator.generate(
                text=sentence,
                speaker=speaker,
                context=[],
                max_audio_length_ms=max_length_ms,
                temperature=temperature,
                topk=topk
            )
            result.generation_time = time.time() - start_time
            
            # Save audio
            torchaudio.save(audio_file, audio.unsqueeze(0).cpu(), self.generator.sample_rate)
            
            # Calculate metrics
            result.duration = audio.shape[0] / self.generator.sample_rate
            result.file_size = os.path.getsize(audio_file)
            result.success = True
            
        except Exception as e:
            result.error = str(e)
            result.success = False
        
        return result
    
    def run_comprehensive_test(self):
        """Run comprehensive parameter testing"""
        print("\n🚀 Starting comprehensive parameter testing...")
        print("=" * 50)
        
        total_combinations = self._count_combinations()
        current_test = 0
        
        # Generate all parameter combinations
        param_combinations = list(itertools.product(
            self.test_params['temperature'],
            self.test_params['topk'],
            self.test_params['speaker'],
            self.test_params['max_length_ms']
        ))
        
        start_time = time.time()
        
        # Test each language
        for language in ['italian', 'english']:
            print(f"\n🌍 Testing {language.upper()} sentences...")
            
            # Test each sentence
            for sentence in self.test_sentences[language]:
                print(f"\n📝 Sentence: \"{sentence}\"")
                
                # Test each parameter combination
                for temp, topk, speaker, max_len in param_combinations:
                    current_test += 1
                    
                    print(f"  [{current_test:3d}/{total_combinations}] "
                          f"T={temp} K={topk} S={speaker} L={max_len}ms", end=" ")
                    
                    # Test this combination
                    result = self._test_single_combination(
                        language, sentence, temp, topk, speaker, max_len
                    )
                    
                    self.results.append(result)
                    
                    if result.success:
                        print(f"✅ {result.duration:.1f}s ({result.generation_time:.1f}s)")
                    else:
                        print(f"❌ {result.error}")
        
        total_time = time.time() - start_time
        
        print(f"\n🏁 Testing completed in {total_time:.1f}s")
        print(f"✅ Successful tests: {sum(1 for r in self.results if r.success)}/{len(self.results)}")
    
    def run_focused_test(self):
        """Run focused test with most promising parameters"""
        print("\n🎯 Running focused parameter test...")
        print("=" * 40)
        
        # Focused parameter set (most promising combinations)
        focused_params = {
            'temperature': [0.7, 0.9],  # Sweet spot for natural speech
            'topk': [30, 50],           # Good balance of quality/diversity
            'speaker': [0, 1],          # Both speakers
            'max_length_ms': [12000]    # Good length for most sentences
        }
        
        total_tests = 2 * 2 * 2 * 1 * (len(self.test_sentences['italian']) + len(self.test_sentences['english']))
        current_test = 0
        
        start_time = time.time()
        
        # Generate focused combinations
        param_combinations = list(itertools.product(
            focused_params['temperature'],
            focused_params['topk'],
            focused_params['speaker'],
            focused_params['max_length_ms']
        ))
        
        # Test each language
        for language in ['italian', 'english']:
            print(f"\n🌍 Testing {language.upper()}...")
            
            for sentence in self.test_sentences[language]:
                print(f"📝 \"{sentence[:30]}...\"")
                
                for temp, topk, speaker, max_len in param_combinations:
                    current_test += 1
                    
                    print(f"  [{current_test:2d}/{total_tests}] "
                          f"T={temp} K={topk} S={speaker}", end=" ")
                    
                    result = self._test_single_combination(
                        language, sentence, temp, topk, speaker, max_len
                    )
                    
                    self.results.append(result)
                    
                    if result.success:
                        print(f"✅ {result.duration:.1f}s")
                    else:
                        print(f"❌ Error")
        
        total_time = time.time() - start_time
        print(f"\n✅ Focused testing completed in {total_time:.1f}s")
    
    def analyze_results(self):
        """Analyze test results and provide recommendations"""
        if not self.results:
            print("❌ No results to analyze")
            return
        
        print(f"\n📊 RESULTS ANALYSIS")
        print("=" * 50)
        
        successful_results = [r for r in self.results if r.success]
        
        if not successful_results:
            print("❌ No successful tests to analyze")
            return
        
        print(f"✅ Successful tests: {len(successful_results)}/{len(self.results)}")
        
        # Language comparison
        italian_results = [r for r in successful_results if r.language == 'italian']
        english_results = [r for r in successful_results if r.language == 'english']
        
        print(f"\n🇮🇹 Italian: {len(italian_results)} tests")
        print(f"🇺🇸 English: {len(english_results)} tests")
        
        # Performance analysis
        if successful_results:
            avg_duration = sum(r.duration for r in successful_results) / len(successful_results)
            avg_gen_time = sum(r.generation_time for r in successful_results) / len(successful_results)
            avg_file_size = sum(r.file_size for r in successful_results) / len(successful_results)
            
            print(f"\n⚡ Performance Averages:")
            print(f"   Audio duration: {avg_duration:.1f}s")
            print(f"   Generation time: {avg_gen_time:.1f}s") 
            print(f"   File size: {avg_file_size/1024:.1f}KB")
        
        # Best parameters analysis
        self._analyze_best_parameters(successful_results)
        
        # Language-specific recommendations
        if italian_results:
            print(f"\n🇮🇹 ITALIAN RECOMMENDATIONS:")
            self._get_language_recommendations(italian_results)
        
        if english_results:
            print(f"\n🇺🇸 ENGLISH RECOMMENDATIONS:")
            self._get_language_recommendations(english_results)
    
    def _analyze_best_parameters(self, results: List[TestResult]):
        """Analyze which parameters work best"""
        print(f"\n🎯 Parameter Analysis:")
        
        # Group by parameter values
        param_stats = {
            'temperature': {},
            'topk': {},
            'speaker': {},
            'max_length_ms': {}
        }
        
        for result in results:
            # Temperature analysis
            temp = result.temperature
            if temp not in param_stats['temperature']:
                param_stats['temperature'][temp] = []
            param_stats['temperature'][temp].append(result.generation_time)
            
            # Similar for other parameters
            for param, value in [
                ('topk', result.topk),
                ('speaker', result.speaker), 
                ('max_length_ms', result.max_length_ms)
            ]:
                if value not in param_stats[param]:
                    param_stats[param][value] = []
                param_stats[param][value].append(result.generation_time)
        
        # Find best values for each parameter
        for param_name, param_data in param_stats.items():
            if param_data:
                best_value = min(param_data.keys(), 
                               key=lambda k: sum(param_data[k]) / len(param_data[k]))
                avg_time = sum(param_data[best_value]) / len(param_data[best_value])
                print(f"   Best {param_name}: {best_value} (avg: {avg_time:.1f}s)")
    
    def _get_language_recommendations(self, results: List[TestResult]):
        """Get recommendations for a specific language"""
        if not results:
            return
        
        # Find fastest generation
        fastest = min(results, key=lambda r: r.generation_time)
        print(f"   ⚡ Fastest: T={fastest.temperature} K={fastest.topk} S={fastest.speaker} ({fastest.generation_time:.1f}s)")
        
        # Find best quality (longest duration relative to generation time)
        best_quality = max(results, key=lambda r: r.duration / r.generation_time if r.generation_time > 0 else 0)
        print(f"   🎵 Best quality: T={best_quality.temperature} K={best_quality.topk} S={best_quality.speaker}")
        
        # Most consistent (low variance in generation time)
        speaker_consistency = {}
        for result in results:
            speaker = result.speaker
            if speaker not in speaker_consistency:
                speaker_consistency[speaker] = []
            speaker_consistency[speaker].append(result.generation_time)
        
        if speaker_consistency:
            most_consistent_speaker = min(speaker_consistency.keys(),
                                        key=lambda s: max(speaker_consistency[s]) - min(speaker_consistency[s]))
            print(f"   🎯 Most consistent speaker: {most_consistent_speaker}")
    
    def save_results(self):
        """Save results to CSV and JSON"""
        if not self.results:
            print("❌ No results to save")
            return
        
        # Save to CSV
        csv_file = os.path.join(self.output_dir, "test_results.csv")
        with open(csv_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Header
            writer.writerow([
                'Language', 'Sentence', 'Temperature', 'TopK', 'Speaker', 
                'MaxLength_ms', 'AudioFile', 'Duration_s', 'GenerationTime_s', 
                'FileSize_bytes', 'Success', 'Error'
            ])
            
            # Data
            for result in self.results:
                writer.writerow([
                    result.language, result.sentence, result.temperature, result.topk,
                    result.speaker, result.max_length_ms, result.audio_file,
                    result.duration, result.generation_time, result.file_size,
                    result.success, result.error or ''
                ])
        
        # Save to JSON for detailed analysis
        json_file = os.path.join(self.output_dir, "test_results.json")
        json_data = []
        for result in self.results:
            json_data.append({
                'language': result.language,
                'sentence': result.sentence,
                'parameters': {
                    'temperature': result.temperature,
                    'topk': result.topk,
                    'speaker': result.speaker,
                    'max_length_ms': result.max_length_ms
                },
                'results': {
                    'audio_file': result.audio_file,
                    'duration': result.duration,
                    'generation_time': result.generation_time,
                    'file_size': result.file_size,
                    'success': result.success,
                    'error': result.error
                }
            })
        
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)
        
        print(f"💾 Results saved:")
        print(f"   📊 CSV: {csv_file}")
        print(f"   📋 JSON: {json_file}")
    
    def print_quick_recommendations(self):
        """Print quick recommendations based on results"""
        successful_results = [r for r in self.results if r.success]
        if not successful_results:
            return
        
        print(f"\n🚀 QUICK RECOMMENDATIONS")
        print("=" * 30)
        
        # Overall best performers
        italian_results = [r for r in successful_results if r.language == 'italian']
        english_results = [r for r in successful_results if r.language == 'english']
        
        if italian_results:
            best_italian = min(italian_results, key=lambda r: r.generation_time)
            print(f"🇮🇹 Best Italian setup:")
            print(f"   Temperature: {best_italian.temperature}")
            print(f"   TopK: {best_italian.topk}")
            print(f"   Speaker: {best_italian.speaker}")
            print(f"   Max Length: {best_italian.max_length_ms}ms")
            print(f"   Performance: {best_italian.generation_time:.1f}s generation")
        
        if english_results:
            best_english = min(english_results, key=lambda r: r.generation_time)
            print(f"\n🇺🇸 Best English setup:")
            print(f"   Temperature: {best_english.temperature}")
            print(f"   TopK: {best_english.topk}")
            print(f"   Speaker: {best_english.speaker}")
            print(f"   Max Length: {best_english.max_length_ms}ms")
            print(f"   Performance: {best_english.generation_time:.1f}s generation")

def main():
    """Main function"""
    print("🧪 CSM Parameter Testing System")
    print("Finding optimal parameters for Italian and English TTS")
    print()
    
    if len(sys.argv) > 1 and sys.argv[1] == "--help":
        print("Usage:")
        print("  python csm_parameter_test.py                 # Focused test (recommended)")
        print("  python csm_parameter_test.py --comprehensive # Full parameter sweep")
        print("  python csm_parameter_test.py --quick         # Quick test with few params")
        return
    
    tester = CSMParameterTester()
    
    # Choose test mode
    if len(sys.argv) > 1 and sys.argv[1] == "--comprehensive":
        print("🔬 Running COMPREHENSIVE test (this will take a while!)")
        tester.run_comprehensive_test()
    elif len(sys.argv) > 1 and sys.argv[1] == "--quick":
        print("⚡ Running QUICK test")
        # Override with minimal parameters for quick test
        tester.test_params = {
            'temperature': [0.9],
            'topk': [50], 
            'speaker': [0, 1],
            'max_length_ms': [12000]
        }
        tester.test_sentences = {
            'italian': ["Ciao, come stai?", "La tecnologia è incredibile."],
            'english': ["Hello, how are you?", "Technology is incredible."]
        }
        tester.run_focused_test()
    else:
        print("🎯 Running FOCUSED test (recommended)")
        tester.run_focused_test()
    
    # Analyze and save results
    tester.analyze_results()
    tester.print_quick_recommendations()
    tester.save_results()
    
    print(f"\n✅ Testing completed!")
    print(f"📁 Check {tester.output_dir}/ for audio files and detailed results")

if __name__ == "__main__":
    # Environment setup
    os.environ['NO_TORCH_COMPILE'] = '1'
    
    main()