// Global variables
let currentSpeech = '';

// Toggle custom style input field
function toggleCustomStyle() {
    const styleSelect = document.getElementById('style');
    const customStyleGroup = document.getElementById('customStyleGroup');
    
    if (styleSelect.value === 'custom') {
        customStyleGroup.style.display = 'block';
    } else {
        customStyleGroup.style.display = 'none';
    }
}

// Generate speech function
async function generateSpeech() {
    const styleSelect = document.getElementById('style');
    const customStyle = document.getElementById('customStyle');
    const prompt = document.getElementById('prompt').value.trim();
    const wordCount = document.getElementById('wordCount').value;
    
    // Validation
    if (!prompt) {
        alert('Please enter a prompt for your speech!');
        return;
    }
    
    // Get the selected style
    let style = styleSelect.value;
    if (style === 'custom') {
        style = customStyle.value.trim();
        if (!style) {
            alert('Please enter a custom style!');
            return;
        }
    }
    
    // Show loading
    showLoading(true);
    
    try {
        // For demo purposes, we'll simulate the AI generation
        // In a real implementation, this would call your Python backend
        const speech = await simulateAIGeneration(prompt, style, wordCount);
        
        // Store the speech
        currentSpeech = speech;
        
        // Display results
        displaySpeech(speech);
        showLoading(false);
        
    } catch (error) {
        console.error('Error generating speech:', error);
        alert('Error generating speech. Please try again.');
        showLoading(false);
    }
}

// Simulate AI generation (replace with actual API call)
async function simulateAIGeneration(prompt, style, wordCount) {
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 2000));
    
    // Generate a sample motivational speech based on the prompt
    const templates = {
        motivational: [
            `I understand that you're facing ${prompt.toLowerCase()}. This is a challenge that many people encounter, but remember, every obstacle is an opportunity for growth. Here are three practical steps to help you overcome this: First, take a moment to acknowledge your feelings without judgment. Second, break down the situation into smaller, manageable parts. Third, focus on what you can control rather than what you can't. Remember, you are stronger than you think, and this moment of difficulty is just a chapter in your story of success. Keep moving forward, one step at a time.`,
            `When you're dealing with ${prompt.toLowerCase()}, it's natural to feel overwhelmed. But let me remind you of something important: you've already survived 100% of your difficult days. This current challenge is no different. Here's what I want you to do: Start by taking three deep breaths. Then, write down one small action you can take right now. Finally, remind yourself that progress, not perfection, is the goal. You have the power within you to transform this situation. Believe in yourself, because I believe in you.`
        ],
        funny: [
            `Oh, ${prompt.toLowerCase()}? That's like trying to eat soup with a fork - frustrating but not impossible! Let me give you the comedy version of how to handle this: First, laugh at the absurdity of the situation (because sometimes life is just ridiculous). Second, turn your problem into a joke (misery loves company, but comedy loves an audience). Third, remember that if you can laugh about it, you can live through it. Plus, think of the great story this will make later! You're not just surviving, you're collecting material for your future stand-up routine.`,
            `So you're dealing with ${prompt.toLowerCase()}? Well, congratulations! You've officially joined the "Life is Testing Me" club. Here's the funny thing about problems: they're like uninvited guests who show up at the worst times. But here's how to handle them: First, give your problem a silly name (like "Grumpy McGrumpface"). Second, imagine it's a cartoon character you can outsmart. Third, remember that one day you'll look back and laugh at how stressed you were. You're basically living in a sitcom right now - embrace the chaos!`
        ],
        serious: [
            `The situation you're describing with ${prompt.toLowerCase()} is significant and deserves your full attention. This is not a time for half-measures or wishful thinking. Here's what you need to do: First, assess the situation objectively and identify the root causes. Second, develop a concrete action plan with measurable steps and timelines. Third, establish accountability measures to ensure you follow through. This challenge requires discipline, focus, and determination. You have the capacity to handle this, but it will require your best effort.`,
            `Facing ${prompt.toLowerCase()} is a serious matter that requires immediate and sustained action. This is not something that will resolve itself or improve with time alone. Here's your action plan: First, gather all relevant information and seek expert advice if necessary. Second, prioritize your actions based on impact and urgency. Third, commit to daily progress, no matter how small. The path forward will be challenging, but your future self will thank you for the effort you invest now.`
        ],
        professional: [
            `In addressing ${prompt.toLowerCase()}, it's essential to approach this situation with a strategic mindset and professional methodology. Here's a structured approach: First, conduct a thorough analysis of the current circumstances and identify key stakeholders. Second, develop a comprehensive plan with clear objectives, timelines, and success metrics. Third, implement the plan systematically while maintaining open communication channels. This approach will ensure sustainable results and professional growth.`,
            `When dealing with ${prompt.toLowerCase()}, maintaining professional standards while achieving desired outcomes is paramount. Here's the recommended methodology: First, gather comprehensive data and conduct a thorough assessment of the situation. Second, formulate a strategic plan that aligns with organizational goals and values. Third, execute the plan with precision while maintaining quality standards and professional integrity. This systematic approach will lead to optimal results.`
        ],
        uplifting: [
            `I want you to know that ${prompt.toLowerCase()} is just a temporary chapter in your amazing journey. You have so much light within you, and this challenge is actually helping you discover strengths you never knew you had. Here's what I want you to do: First, take a moment to celebrate how far you've already come. Second, surround yourself with people who see your potential and believe in you. Third, remember that every sunrise brings new possibilities. You are capable of incredible things, and this moment is preparing you for something wonderful.`,
            `Let me remind you that ${prompt.toLowerCase()} is not the end of your story - it's the beginning of a beautiful transformation. You are so much stronger than you realize, and this challenge is here to help you grow. Here's your path forward: First, embrace the journey with an open heart and mind. Second, find beauty in the small moments and progress. Third, trust that the universe is conspiring in your favor. You are worthy of all the good things coming your way.`
        ]
    };
    
    // Get random template for the selected style
    const styleTemplates = templates[style] || templates.motivational;
    const randomTemplate = styleTemplates[Math.floor(Math.random() * styleTemplates.length)];
    
    // Adjust word count
    const words = randomTemplate.split(' ');
    if (words.length > wordCount) {
        return words.slice(0, wordCount).join(' ');
    }
    
    return randomTemplate;
}

// Display the generated speech
function displaySpeech(speech) {
    const resultSection = document.getElementById('resultSection');
    const speechContent = document.getElementById('speechContent');
    
    speechContent.textContent = speech;
    resultSection.style.display = 'block';
    
    // Scroll to results
    resultSection.scrollIntoView({ behavior: 'smooth' });
}

// Generate audio (simulated)
async function generateAudio() {
    const voiceSelect = document.getElementById('voiceSelect');
    const audioBtn = document.getElementById('audioBtn');
    const audioPlayer = document.getElementById('audioPlayer');
    
    if (!currentSpeech) {
        alert('Please generate a speech first!');
        return;
    }
    
    // Show loading state
    audioBtn.textContent = 'Generating Audio...';
    audioBtn.disabled = true;
    
    try {
        // Simulate audio generation delay
        await new Promise(resolve => setTimeout(resolve, 1500));
        
        // In a real implementation, this would call IBM Watson TTS API
        // For now, we'll show a message about the selected voice
        const selectedVoice = voiceSelect.options[voiceSelect.selectedIndex].text;
        
        audioPlayer.innerHTML = `
            <div style="background: #f0f9ff; padding: 20px; border-radius: 8px; border: 2px solid #0ea5e9;">
                <h4>🎵 Audio Generated Successfully!</h4>
                <p><strong>Voice:</strong> ${selectedVoice}</p>
                <p><strong>Text Length:</strong> ${currentSpeech.split(' ').length} words</p>
                <p style="color: #666; font-size: 14px;">
                    Note: This is a demo. In the full version, you would hear the actual audio 
                    generated by IBM Watson's text-to-speech service.
                </p>
            </div>
        `;
        
        audioPlayer.style.display = 'block';
        
    } catch (error) {
        console.error('Error generating audio:', error);
        alert('Error generating audio. Please try again.');
    } finally {
        // Reset button
        audioBtn.textContent = '🔊 Generate Audio';
        audioBtn.disabled = false;
    }
}

// Show/hide loading spinner
function showLoading(show) {
    const loading = document.getElementById('loading');
    const formSection = document.querySelector('.form-section');
    
    if (show) {
        loading.style.display = 'block';
        formSection.style.opacity = '0.5';
        formSection.style.pointerEvents = 'none';
    } else {
        loading.style.display = 'none';
        formSection.style.opacity = '1';
        formSection.style.pointerEvents = 'auto';
    }
}

// Add some interactive features
document.addEventListener('DOMContentLoaded', function() {
    // Add smooth transitions
    const inputs = document.querySelectorAll('input, textarea, select');
    inputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.parentElement.style.transform = 'scale(1.02)';
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.style.transform = 'scale(1)';
        });
    });
    
    // Add character counter for prompt
    const promptTextarea = document.getElementById('prompt');
    const promptLabel = promptTextarea.previousElementSibling;
    
    promptTextarea.addEventListener('input', function() {
        const charCount = this.value.length;
        if (charCount > 0) {
            promptLabel.textContent = `What do you need motivation for? (${charCount} characters)`;
        } else {
            promptLabel.textContent = 'What do you need motivation for?';
        }
    });
    
    // Add word count validation
    const wordCountInput = document.getElementById('wordCount');
    wordCountInput.addEventListener('change', function() {
        const value = parseInt(this.value);
        if (value < 100) {
            this.value = 100;
        } else if (value > 500) {
            this.value = 500;
        }
    });
});
