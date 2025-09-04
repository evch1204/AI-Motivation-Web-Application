from flask import Flask, request, jsonify, render_template_string
from flask_cors import CORS
import os
import sys
import json

# Add the current directory to Python path to import notebook functions
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__)
CORS(app)

# Import the speech generation function from your notebook
try:
    from transformers import AutoTokenizer, AutoModelForCausalLM
    import torch
    
    # Initialize the model (this would be done once at startup)
    MODEL = "gpt2"
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    model = AutoModelForCausalLM.from_pretrained(MODEL)
    model.eval()
    
    def generate_motivation(prompt: str, style: str = "motivational", word_count: int = 300) -> str:
        try:
            input_text = (
                f"Write a {style} motivational speech addressing this EXACT situation: '{prompt}'\n\n"
                "Guidelines:\n"
                "1. First acknowledge the specific feeling/concern\n"
                "2. Then provide 3 practical steps to overcome it\n"
                "3. Share an inspiring example or metaphor\n"
                "4. End with powerful encouragement\n"
                f"Length: Exactly {word_count} words\n\n"
                "Speech:\n"
            )

            max_new_tokens = int(word_count * 1.5)
            inputs = tokenizer(
                input_text,
                return_tensors="pt",
                truncation=True,
                max_length=1024
            )

            with torch.no_grad():
                outputs = model.generate(
                    inputs.input_ids, 
                    attention_mask=inputs.attention_mask,
                    max_new_tokens=max_new_tokens,
                    do_sample=True,
                    temperature=0.7,
                    top_p=0.9,
                    top_k=40,
                    repetition_penalty=1.4,
                    no_repeat_ngram_size=5,
                    pad_token_id=tokenizer.eos_token_id
                )

            full_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
            speech = full_text.split("Speech:", 1)[-1].strip()
            speech = speech.split("User:")[0].split("###")[0].split("Guidelines:")[0].strip()

            if not any(word.lower() in speech.lower() for word in prompt.split()[:5]):
                return generate_motivation(prompt, style, word_count)

            words = speech.split()
            if len(words) > word_count:
                speech = " ".join(words[:word_count])
            elif len(words) < word_count // 2:
                return generate_motivation(prompt, style, word_count)

            return speech

        except Exception as e:
            print(f"Error generating speech: {e}")
            return f"Error generating speech: {str(e)}"
    
    AI_AVAILABLE = True

except ImportError as e:
    print(f"AI dependencies not available: {e}")
    AI_AVAILABLE = False
    
    def generate_motivation(prompt: str, style: str = "motivational", word_count: int = 300) -> str:
        # Fallback template-based generation
        templates = {
            "motivational": f"I understand that you're facing {prompt.lower()}. This is a challenge that many people encounter, but remember, every obstacle is an opportunity for growth. Here are three practical steps to help you overcome this: First, take a moment to acknowledge your feelings without judgment. Second, break down the situation into smaller, manageable parts. Third, focus on what you can control rather than what you can't. Remember, you are stronger than you think, and this moment of difficulty is just a chapter in your story of success. Keep moving forward, one step at a time.",
            "funny": f"Oh, {prompt.lower()}? That's like trying to eat soup with a fork - frustrating but not impossible! Let me give you the comedy version of how to handle this: First, laugh at the absurdity of the situation. Second, turn your problem into a joke. Third, remember that if you can laugh about it, you can live through it. Plus, think of the great story this will make later!",
            "serious": f"The situation you're describing with {prompt.lower()} is significant and deserves your full attention. This is not a time for half-measures or wishful thinking. Here's what you need to do: First, assess the situation objectively and identify the root causes. Second, develop a concrete action plan with measurable steps and timelines. Third, establish accountability measures to ensure you follow through.",
            "professional": f"In addressing {prompt.lower()}, it's essential to approach this situation with a strategic mindset and professional methodology. Here's a structured approach: First, conduct a thorough analysis of the current circumstances and identify key stakeholders. Second, develop a comprehensive plan with clear objectives, timelines, and success metrics. Third, implement the plan systematically while maintaining open communication channels.",
            "uplifting": f"I want you to know that {prompt.lower()} is just a temporary chapter in your amazing journey. You have so much light within you, and this challenge is actually helping you discover strengths you never knew you had. Here's what I want you to do: First, take a moment to celebrate how far you've already come. Second, surround yourself with people who see your potential and believe in you. Third, remember that every sunrise brings new possibilities."
        }
        
        base_template = templates.get(style, templates["motivational"])
        words = base_template.split()
        
        if len(words) > word_count:
            return " ".join(words[:word_count])
        return base_template

@app.route('/')
def index():
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI Motivation Speech Generator</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
            .container { max-width: 800px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
            h1 { color: #333; text-align: center; }
            .form-group { margin-bottom: 20px; }
            label { display: block; margin-bottom: 5px; font-weight: bold; }
            input, select, textarea { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 5px; font-size: 16px; }
            button { background: #007bff; color: white; padding: 12px 24px; border: none; border-radius: 5px; cursor: pointer; font-size: 16px; }
            button:hover { background: #0056b3; }
            .result { margin-top: 30px; padding: 20px; background: #f8f9fa; border-radius: 5px; border-left: 4px solid #007bff; }
            .status { color: #666; font-style: italic; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 AI Motivation Speech Generator</h1>
            <p class="status">AI Model Status: {{ "Available" if ai_available else "Fallback Mode (Dependencies not installed)" }}</p>
            
            <div class="form-group">
                <label for="style">Speech Style:</label>
                <select id="style">
                    <option value="motivational">Motivational</option>
                    <option value="funny">Funny</option>
                    <option value="serious">Serious</option>
                    <option value="professional">Professional</option>
                    <option value="uplifting">Uplifting</option>
                </select>
            </div>
            
            <div class="form-group">
                <label for="prompt">What do you need motivation for?</label>
                <textarea id="prompt" rows="4" placeholder="Describe your situation..."></textarea>
            </div>
            
            <div class="form-group">
                <label for="wordCount">Word Count:</label>
                <input type="number" id="wordCount" value="300" min="100" max="500">
            </div>
            
            <button onclick="generateSpeech()">Generate Speech</button>
            
            <div id="result" class="result" style="display: none;">
                <h3>Generated Speech:</h3>
                <div id="speechContent"></div>
            </div>
        </div>
        
        <script>
            async function generateSpeech() {
                const style = document.getElementById('style').value;
                const prompt = document.getElementById('prompt').value;
                const wordCount = document.getElementById('wordCount').value;
                
                if (!prompt) {
                    alert('Please enter a prompt!');
                    return;
                }
                
                const response = await fetch('/generate', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ style, prompt, word_count: parseInt(wordCount) })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    document.getElementById('speechContent').textContent = data.speech;
                    document.getElementById('result').style.display = 'block';
                } else {
                    alert('Error: ' + data.error);
                }
            }
        </script>
    </body>
    </html>
    ''', ai_available=AI_AVAILABLE)

@app.route('/generate', methods=['POST'])
def generate_speech():
    try:
        data = request.get_json()
        style = data.get('style', 'motivational')
        prompt = data.get('prompt', '')
        word_count = data.get('word_count', 300)
        
        if not prompt:
            return jsonify({'success': False, 'error': 'Prompt is required'})
        
        # Generate the speech
        speech = generate_motivation(prompt, style, word_count)
        
        return jsonify({
            'success': True,
            'speech': speech,
            'style': style,
            'word_count': len(speech.split()),
            'ai_model': 'GPT-2' if AI_AVAILABLE else 'Template-based'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'ai_available': AI_AVAILABLE,
        'model': 'GPT-2' if AI_AVAILABLE else 'Template-based'
    })

if __name__ == '__main__':
    print("🚀 Starting AI Motivation Speech Generator...")
    if AI_AVAILABLE:
        print("✅ AI Model (GPT-2) loaded successfully")
    else:
        print("⚠️  AI Model not available, using fallback templates")
        print("   Install dependencies: pip install torch transformers")
    
    print("🌐 Server running at http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
