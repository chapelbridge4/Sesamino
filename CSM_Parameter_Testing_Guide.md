# CSM Parameter Testing System Guide

## 🧪 Overview

The `csm_parameter_test.py` system provides comprehensive testing of CSM (Sesame) Text-to-Speech parameters to find optimal configurations for Italian and English speech generation.

## 🎯 What It Tests

### Parameters Under Test

| Parameter | Values | Description |
|-----------|--------|-------------|
| **Temperature** | 0.5, 0.7, 0.9, 1.1 | Controls creativity/naturalness (lower = more focused) |
| **TopK** | 20, 30, 50, 100 | Word selection diversity (lower = more focused) |
| **Speaker** | 0, 1 | Different voice characteristics |
| **Max Length** | 8s, 12s, 15s | Maximum audio generation length |

### Test Sentences

#### 🇮🇹 Italian Test Phrases
- "Ciao, come stai oggi?"
- "La tecnologia moderna è incredibile."
- "Mi piace molto la musica italiana."
- "Il sole splende nel cielo azzurro."
- "Buongiorno, spero che tu stia bene."

#### 🇺🇸 English Test Phrases
- "Hello, how are you today?"
- "Modern technology is incredible."
- "I really enjoy Italian music."
- "The sun shines in the blue sky."
- "Good morning, I hope you are well."

## 🚀 Usage

### Prerequisites
- `test_csm_basic.py` must work correctly first
- CSM environment properly set up
- Sufficient disk space for audio files

### Running Tests

```bash
# Recommended: Focused test (fast but comprehensive)
python csm_parameter_test.py

# Complete parameter sweep (WARNING: very long!)
python csm_parameter_test.py --comprehensive

# Quick test with minimal parameters
python csm_parameter_test.py --quick

# Show help and options
python csm_parameter_test.py --help
```

## 📊 Output and Analysis

### Generated Files

#### Audio Files
- **Location**: `test_results/` directory
- **Naming**: `{language}_{sentence}_{parameters}.wav`
- **Example**: `italian_Ciao_come_stai_t0.9_k50_s0_l12000.wav`

#### Data Export
- **`test_results.csv`** - Tabular data for Excel/spreadsheet analysis
- **`test_results.json`** - Structured data for programmatic analysis

### Automatic Analysis Features

#### ✅ Performance Metrics
- Generation time per audio clip
- Audio duration analysis  
- File size statistics
- Success/failure tracking

#### 📈 Language Comparison
- Italian vs English performance side-by-side
- Language-specific optimization recommendations
- Quality assessment per language

#### 🎯 Smart Recommendations
- **Fastest Generation**: Best parameters for speed
- **Best Quality**: Optimal parameters for audio quality
- **Most Consistent**: Most reliable parameter combinations
- **Language-Specific**: Tailored recommendations for Italian vs English

#### 🏆 Best Practice Identification
- Automatic identification of optimal configurations
- Performance vs quality trade-off analysis
- Consistency analysis across different sentences

## 📋 Sample Output

```
🧪 CSM Parameter Testing System
==================================================
📁 Output directory: test_results
🔢 Parameter combinations: 48
📝 Test sentences: 10

🌍 Testing ITALIAN sentences...
📝 Sentence: "Ciao, come stai oggi?"
  [ 1/48] T=0.7 K=30 S=0 L=12000ms ✅ 2.3s (1.8s)
  [ 2/48] T=0.7 K=30 S=1 L=12000ms ✅ 2.1s (1.9s)
  ...

📊 RESULTS ANALYSIS
==================================================
✅ Successful tests: 46/48
🇮🇹 Italian: 23 tests
🇺🇸 English: 23 tests

🚀 QUICK RECOMMENDATIONS
==============================
🇮🇹 Best Italian setup:
   Temperature: 0.9
   TopK: 50
   Speaker: 0
   Max Length: 12000ms
   Performance: 1.7s generation

🇺🇸 Best English setup:
   Temperature: 0.7
   TopK: 30
   Speaker: 1
   Max Length: 12000ms
   Performance: 1.5s generation
```

## 🎛️ Parameter Optimization Guide

### Temperature Settings
- **0.5**: Very focused, consistent but potentially robotic
- **0.7**: Good balance of consistency and naturalness *(recommended)*
- **0.9**: More natural but slightly less predictable *(default)*
- **1.1**: Most creative but potentially inconsistent

### TopK Settings
- **20**: Very focused vocabulary, consistent pronunciation
- **30**: Good balance *(often optimal)*
- **50**: More diverse, natural speech *(default)*
- **100**: Maximum diversity, potentially less consistent

### Speaker Selection
- **Speaker 0**: Often faster generation
- **Speaker 1**: Sometimes better for specific languages
- Test both to find the best voice for your use case

### Audio Length Optimization
- **8000ms**: Fastest generation, suitable for short responses
- **12000ms**: Good balance *(recommended for most cases)*
- **15000ms**: Longer responses, slower generation

## 🔍 Advanced Analysis

### CSV Data Fields
```csv
Language,Sentence,Temperature,TopK,Speaker,MaxLength_ms,
AudioFile,Duration_s,GenerationTime_s,FileSize_bytes,Success,Error
```

### JSON Structure
```json
{
  "language": "italian",
  "sentence": "Ciao, come stai oggi?",
  "parameters": {
    "temperature": 0.9,
    "topk": 50,
    "speaker": 0,
    "max_length_ms": 12000
  },
  "results": {
    "audio_file": "path/to/audio.wav",
    "duration": 2.3,
    "generation_time": 1.8,
    "file_size": 120456,
    "success": true,
    "error": null
  }
}
```

## 💡 Tips for Best Results

### For Italian
- Start with Temperature 0.9, TopK 50
- Test both speakers to find better Italian pronunciation
- Shorter sentences often work better than longer ones

### For English  
- Temperature 0.7-0.8 often produces more natural results
- TopK 30-50 provides good balance
- English generally performs better than Italian (as expected)

### Performance Optimization
- Use the focused test mode for initial exploration
- Run comprehensive tests only when you need exhaustive data
- Monitor GPU memory usage during long test runs

## 🚨 Important Notes

- **Model Loading**: CSM model loads once and is reused for all tests
- **Disk Space**: Each test generates a WAV file (~100-500KB each)
- **Time Requirements**: 
  - Quick test: ~2-5 minutes
  - Focused test: ~10-15 minutes  
  - Comprehensive test: ~1-2 hours
- **GPU Recommended**: Tests will be much slower on CPU-only systems

## 🔧 Troubleshooting

### Common Issues
- **"CSM not available"**: Run `python test_csm_basic.py` first
- **CUDA out of memory**: Reduce test combinations or restart Python
- **Slow generation**: Normal on CPU, much faster with GPU

### Performance Tips
- Close other applications to free up GPU memory
- Run tests during low system usage periods
- Monitor disk space in `test_results/` directory

## 📈 Next Steps

After running the parameter tests:

1. **Review Console Output**: Check immediate recommendations
2. **Analyze CSV Data**: Import into Excel/Google Sheets for detailed analysis
3. **Listen to Audio Samples**: Subjectively evaluate the best parameter combinations
4. **Update Your Applications**: Use the optimal parameters in `conversation_fast_en.py` or your own projects
5. **Document Your Findings**: Keep notes on what works best for your specific use cases

---

*Created for the Sesamino-Clean CSM testing environment*