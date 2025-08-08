# 🇮🇹 Sesamino - Italian Text-to-Speech with CSM + Ollama

Sesamino is an advanced Italian text-to-speech conversation system that combines **CSM-1B (Sesame)** neural speech synthesis with **Ollama's Llama 3.2:3b** for natural Italian conversations.

## 🎯 Main Objective

The primary goal is to make AI models speak fluent, natural Italian with proper pronunciation, stress patterns, and phonetic accuracy using state-of-the-art TTS technology.

## ✨ Features

- **🤖 Intelligent Conversations**: Powered by Llama 3.2:3b via Ollama
- **🎵 High-Quality Speech**: CSM-1B neural TTS for natural Italian voice
- **🔤 Phonetic Enhancement**: Advanced Italian phonetic processing and pronunciation guides
- **⚡ Performance Optimized**: Fast generation with GPU acceleration support
- **🧪 Comprehensive Testing**: Extensive test suite for Italian pronunciation quality
- **📊 Parameter Testing**: Detailed analysis of TTS parameters (temperature, top-k, speed, length)

## 📋 Requirements

- **Python 3.8+**
- **PyTorch** with CUDA support (recommended)
- **Ollama** with Llama 3.2:3b model
- **CSM-1B** (Sesame) TTS model
- **torchaudio** for audio processing

## 🚀 Quick Start

1. **Install CSM and dependencies**:
   ```bash
   # First verify installation
   python verify_installation.py
   ```

2. **Start Ollama**:
   ```bash
   ollama serve
   ollama pull llama3.2:3b
   ```

3. **Test basic functionality**:
   ```bash
   python test_csm_basic.py
   ```

4. **Run Italian conversation**:
   ```bash
   python conversazione_simple.py
   ```

## 📁 File Structure

### Core Conversation Files

- **`conversazione_simple.py`** - Main Italian conversation system
  - Simple and user-friendly Italian TTS conversation
  - Uses natural Italian prompts for Llama responses
  - Optimized for Italian pronunciation and cultural context

- **`conversation_fast_en.py`** - English conversation system (performance optimized)
  - Fast English conversation mode with performance monitoring
  - Model caching and GPU optimizations
  - Supports interactive and single-message modes

### Testing & Analysis Files

- **`test_csm_basic.py`** - Basic CSM functionality test
  - Verifies CSM installation and basic TTS generation
  - Must work before using other conversation systems

- **`csm_italian_context.py`** - Advanced Italian pronunciation enhancement
  - Phonetic processing system for better Italian pronunciation
  - Context-based pronunciation improvement
  - Comprehensive Italian phonetic mapping and stress patterns
  - Generates pronunciation guides and performance analysis

- **`csm_parameter_test.py`** - TTS parameter optimization
  - Tests different temperature, top-k, speed, and length settings
  - Generates systematic parameter comparison tests
  - Helps find optimal settings for Italian speech quality

### Test Results & Audio Output

- **`conversation_output/`** - English conversation audio files
- **`conversazione_output/`** - Italian conversation audio files  
- **`test_results/`** - Parameter testing results (comprehensive)
- **`test_results_easy/`** - Simplified parameter test results
- **`italian_pronunciation_tests/`** - Italian pronunciation enhancement results

### Utility Files

- **`verify_installation.py`** - Installation verification script
- **`promettenti.py`** - Promising experiments and features
- **`setup_csm_clean.bat`** - Windows setup script for CSM
- **`test_italian.wav`**, **`test_output.wav`** - Sample audio files

## 🎵 Usage Examples

### Italian Conversation
```bash
# Interactive Italian conversation
python conversazione_simple.py

# Single Italian message
python conversazione_simple.py "Ciao, come stai oggi?"
```

### English Conversation (Fast Mode)
```bash
# Interactive English conversation with performance monitoring
python conversation_fast_en.py

# Performance test mode
python conversation_fast_en.py
# Choose option 3 for performance testing
```

### Italian Pronunciation Testing
```bash
# Full Italian pronunciation test suite
python csm_italian_context.py

# Test specific Italian phrase
python csm_italian_context.py "La musica italiana è molto bella"

# Quick demo
python csm_italian_context.py --demo
```

### Parameter Optimization
```bash
# Run comprehensive parameter tests
python csm_parameter_test.py

# Quick parameter test
python csm_parameter_test.py --quick
```

## 🔧 Configuration

### CSM Parameters
- **Temperature**: 0.5-1.1 (controls speech variation)
- **Top-K**: 20-100 (vocabulary focus)
- **Speed**: 0-1 (speech rate)  
- **Max Length**: 8000-15000ms (audio duration)

### Ollama Settings
- **Model**: llama3.2:3b (optimized for conversational Italian)
- **Temperature**: 0.7 (balanced creativity/consistency)
- **Max Tokens**: 80-100 (short, natural responses)

## 🎯 Italian Language Features

### Phonetic Processing
- Italian consonant cluster handling (gli, gn, sc, ch, gh)
- Proper vowel stress patterns (à, è, é, ì, ò, ó, ù)
- Common word phonetic mappings (ciao → CHAH-oh, grazie → GRAH-tsee-eh)

### Context Enhancement
- Progressive Italian complexity training
- Natural Italian conversation priming
- Phonetic pronunciation guidance
- Syllable separation and stress marking

## 📊 Performance

- **Model Loading**: ~2-5 seconds (GPU) / ~10-15 seconds (CPU)
- **Text Generation**: ~1-3 seconds per response
- **Audio Generation**: ~2-5 seconds for 10-second audio
- **Total Response Time**: ~3-8 seconds end-to-end

## 🤝 Contributing

1. Ensure `test_csm_basic.py` passes all tests
2. Test your changes with both Italian and English modes
3. Run parameter optimization tests for new features
4. Update pronunciation guides for Italian language improvements

## 📜 License

This project uses CSM (Sesame) for TTS and Ollama for language modeling. Please respect their respective licenses and usage terms.

## 🔍 Troubleshooting

1. **CSM Not Loading**: Run `python verify_installation.py`
2. **Ollama Connection Issues**: Ensure `ollama serve` is running
3. **Poor Italian Pronunciation**: Use `csm_italian_context.py` for enhancement
4. **Performance Issues**: Check GPU availability and model caching

---

**🎉 Enjoy natural Italian conversations with AI!** 

*Main objective: Making AI speak beautiful, natural Italian through advanced neural TTS and intelligent language processing.*