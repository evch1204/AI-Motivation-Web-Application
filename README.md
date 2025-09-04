# AI Motivation Web Application 🚀

An intelligent web application that generates personalized motivational speeches using AI and converts them to audio using IBM Watson's text-to-speech technology.

## ✨ Features

- **AI-Powered Speech Generation**: Uses GPT-2 model to create motivational content based on user prompts
- **Multiple Speech Styles**: Choose from various styles including motivational, funny, serious, professional, and uplifting
- **Customizable Content**: Generate speeches with specific word counts and tailored to your situation
- **Text-to-Speech Conversion**: Convert generated speeches to high-quality audio using IBM Watson
- **Smart Voice Selection**: Machine learning-based voice recommendation system
- **Interactive UI**: User-friendly interface built with Jupyter widgets
- **Multi-language Support**: Access to voices in multiple languages (English, French, German, Spanish, Japanese, Korean, Dutch, Portuguese)

## 🛠️ Technology Stack

- **AI/ML**: 
  - GPT-2 (Hugging Face Transformers)
  - Scikit-learn for voice recommendation
- **Text-to-Speech**: IBM Watson Text-to-Speech API
- **UI Framework**: Jupyter widgets (ipywidgets)
- **Programming Language**: Python 3.11
- **Dependencies**: PyTorch, Transformers, IBM Watson SDK

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Jupyter Notebook or JupyterLab
- IBM Watson API credentials

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-motivation-web-app.git
   cd ai-motivation-web-app
   ```

2. **Install required packages**
   ```bash
   pip install torch transformers ibm-watson ipywidgets pandas scikit-learn
   ```

3. **Set up IBM Watson credentials**
   - Sign up for IBM Watson services
   - Get your API key and service URL
   - Update the credentials in the notebook:
     ```python
     api_key = "your_api_key_here"
     url = "your_service_url_here"
     ```

4. **Run the application**
   ```bash
   jupyter notebook
   ```
   Then open `speechGenerator (2).ipynb`

## 📖 Usage

### Basic Speech Generation

1. **Choose your style**: Select from predefined styles or enter a custom one
2. **Enter your situation**: Describe what you need motivation for
3. **Generate speech**: Click the generate button to create your personalized speech
4. **Convert to audio**: Use the text-to-speech feature to hear your speech

### Advanced Features

- **Voice Selection**: Choose from 30+ available voices
- **ML Voice Recommendation**: Let the system suggest the best voice based on gender, language, and style preferences
- **Custom Word Count**: Generate speeches with specific length requirements

## 🔧 Configuration

### Speech Generation Parameters

- **Temperature**: Controls creativity (0.7 recommended)
- **Top-p**: Nucleus sampling parameter (0.9 recommended)
- **Top-k**: Limits vocabulary diversity (40 recommended)
- **Repetition Penalty**: Prevents repetitive content (1.4 recommended)

### Available Voice Styles

- **Professional**: Clear, authoritative voices
- **Expressive**: Emotional, dynamic voices
- **Casual**: Friendly, approachable voices
- **Multi-language**: Support for English, French, German, Spanish, Japanese, Korean, Dutch, Portuguese

## 📁 Project Structure

```
ai-motivation-web-app/
├── speechGenerator (2).ipynb    # Main application notebook
├── README.md                    # This file
└── output.mp3                   # Generated audio output (created at runtime)
```

## 🤝 Contributing

We welcome contributions! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

### Development Setup

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Hugging Face** for the Transformers library and GPT-2 model
- **IBM Watson** for text-to-speech capabilities
- **Jupyter** for the interactive development environment

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/ai-motivation-web-app/issues) page
2. Create a new issue with detailed information
3. Include your Python version and error messages

## 🔮 Future Enhancements

- [ ] Web-based interface (Flask/Django)
- [ ] User authentication and speech history
- [ ] More AI models (GPT-3, BERT, etc.)
- [ ] Real-time speech generation
- [ ] Mobile app support
- [ ] Social sharing features

---

**Made with ❤️ and AI**

*Transform your thoughts into inspiring speeches with the power of artificial intelligence.*
