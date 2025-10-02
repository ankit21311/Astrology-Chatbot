// Main JavaScript functionality for RajYogi Chatbot

// Global variables for language and user data
let currentLanguage = 'english';
let userData = {};
let currentStep = 1;

// Translations object
const translations = {
    english: {
        // Step 2 - Details Form
        formTitle: "Tell me about yourself",
        formSubtitle: "Enter your birth details for your personalized reading",
        nameLabel: "Full Name",
        dobLabel: "Date of Birth",
        timeLabel: "Time of Birth (Optional)",
        placeLabel: "Place of Birth",
        countryLabel: "Country",
        getReadingText: "Get My Reading",
        
        // Step 3 - Insights
        insightsTitle: "Your Cosmic Reading",
        insightsSubtitle: "Based on your birth details",
        startChatText: "Start Conversation",
        
        // Step 4 - Chat
        chatTitle: "Continue Your Journey",
        chatSubtitle: "Ask me anything about your horoscope",
        backToInsights: "Back to Insights",
        
        // Loading and messages
        loadingMessage: "Consulting the stars...",
        nameRequired: "Please enter your name and date of birth at minimum.",
        errorOccurred: "An error occurred. Please try again.",
        
        // Insights sections
        sunSign: "Sun Sign",
        moonSign: "Moon Sign", 
        ascendant: "Ascendant",
        yourStrengths: "Your Strengths",
        yourChallenges: "Areas for Growth",
        careerSuggestion: "Career Guidance",
        recommendedGems: "Recommended Gems",
        affirmation: "Daily Affirmation",
        
        // Chat placeholders
        chatPlaceholder: "Ask me anything about your horoscope..."
    },
    hindi: {
        // Step 2 - Details Form
        formTitle: "अपने बारे में बताएं",
        formSubtitle: "अपने व्यक्तिगत पाठ के लिए अपना जन्म विवरण दर्ज करें",
        nameLabel: "पूरा नाम",
        dobLabel: "जन्म तिथि",
        timeLabel: "जन्म समय (वैकल्पिक)",
        placeLabel: "जन्म स्थान",
        countryLabel: "देश",
        getReadingText: "मेरी राशिफल पढ़ें",
        
        // Step 3 - Insights
        insightsTitle: "आपका ब्रह्मांडीय पाठ",
        insightsSubtitle: "आपके जन्म विवरण के आधार पर",
        startChatText: "बातचीत शुरू करें",
        
        // Step 4 - Chat
        chatTitle: "अपनी यात्रा जारी रखें",
        chatSubtitle: "अपनी राशिफल के बारे में कुछ भी पूछें",
        backToInsights: "अंतर्दृष्टि पर वापस जाएं",
        
        // Loading and messages
        loadingMessage: "सितारों से सलाह ली जा रही है...",
        nameRequired: "कृपया कम से कम अपना नाम और जन्म तिथि दर्ज करें।",
        errorOccurred: "एक त्रुटि हुई। कृपया पुनः प्रयास करें।",
        
        // Insights sections
        sunSign: "सूर्य राशि",
        moonSign: "चंद्र राशि",
        ascendant: "लग्न",
        yourStrengths: "आपकी शक्तियां",
        yourChallenges: "विकास क्षेत्र",
        careerSuggestion: "करियर मार्गदर्शन",
        recommendedGems: "सुझाए गए रत्न",
        affirmation: "दैनिक प्रतिज्ञान",
        
        // Chat placeholders
        chatPlaceholder: "अपनी राशिफल के बारे में कुछ भी पूछें..."
    }
};

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
});

function initializeApp() {
    // Show first step (language selection)
    goToStep(1);
    
    // Set up event listeners
    setupEventListeners();
}

function setupEventListeners() {
    // Form submission
    const form = document.getElementById('astrologyForm');
    if (form) {
        form.addEventListener('submit', handleFormSubmission);
    }
    
    // Chat input
    const chatInput = document.getElementById('chatInput');
    const sendChatBtn = document.getElementById('sendChatBtn');
    
    if (chatInput) {
        chatInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendChatMessage();
            }
        });
    }
    
    if (sendChatBtn) {
        sendChatBtn.addEventListener('click', sendChatMessage);
    }
}

// Step navigation
function goToStep(step) {
    // Hide all steps
    const steps = document.querySelectorAll('.step-container');
    steps.forEach(s => s.classList.remove('active'));
    
    // Show target step
    const targetStep = document.getElementById(`step${step}-${getStepName(step)}`);
    if (targetStep) {
        targetStep.classList.add('active');
        currentStep = step;
    }
}

function getStepName(step) {
    const names = {
        1: 'language',
        2: 'details', 
        3: 'insights',
        4: 'chat'
    };
    return names[step] || 'language';
}

// Language selection
function selectLanguage(language) {
    currentLanguage = language;
    
    // Update language display
    const languageDisplay = document.getElementById('currentLanguage');
    if (languageDisplay) {
        languageDisplay.textContent = language === 'english' ? 'English' : 'हिंदी';
    }
    
    // Update all text content
    updateLanguageContent();
    
    // Move to details form
    goToStep(2);
}

// Update content based on selected language
function updateLanguageContent() {
    const t = translations[currentLanguage];
    
    // Update form labels and placeholders
    updateElement('formTitle', t.formTitle);
    updateElement('formSubtitle', t.formSubtitle);
    updateElement('nameLabel', t.nameLabel);
    updateElement('dobLabel', t.dobLabel);
    updateElement('timeLabel', t.timeLabel);
    updateElement('placeLabel', t.placeLabel);
    updateElement('countryLabel', t.countryLabel);
    updateElement('getReadingText', t.getReadingText);
    
    // Update insights content
    updateElement('insightsTitle', t.insightsTitle);
    updateElement('insightsSubtitle', t.insightsSubtitle);
    updateElement('startChatText', t.startChatText);
    
    // Update chat content
    updateElement('chatTitle', t.chatTitle);
    updateElement('chatSubtitle', t.chatSubtitle);
    updateElement('backToInsights', t.backToInsights);
    
    // Update placeholders
    const chatInput = document.getElementById('chatInput');
    if (chatInput) {
        chatInput.placeholder = t.chatPlaceholder;
    }
}

function updateElement(id, text) {
    const element = document.getElementById(id);
    if (element && text) {
        element.textContent = text;
    }
}

// Form submission handler
async function handleFormSubmission(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const name = formData.get('name');
    const dob = formData.get('dob');
    const time = formData.get('time');
    const place = formData.get('place');
    const country = formData.get('country');
    
    // Validation
    if (!name || !dob) {
        alert(translations[currentLanguage].nameRequired);
        return;
    }
    
    // Store user data
    userData = {
        name,
        dob,
        time_of_birth: time,
        place_of_birth: place,
        country,
        language: currentLanguage
    };
    
    // Show loading
    showLoading();
    
    try {
        // Get astrological reading
        const response = await fetch('/api/reading', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(userData)
        });
        
        const result = await response.json();
        
        if (result.success) {
            // Store the reading data
            userData.reading = result.data;
            userData.narrative = result.narrative;
            
            // Show insights
            displayInsights(result.data, result.narrative);
            goToStep(3);
        } else {
            throw new Error(result.error);
        }
    } catch (error) {
        console.error('Error getting reading:', error);
        alert(translations[currentLanguage].errorOccurred);
    } finally {
        hideLoading();
    }
}

// Display insights
function displayInsights(data, narrative) {
    const container = document.getElementById('insightsContent');
    if (!container) return;
    
    const t = translations[currentLanguage];
    
    let html = '';
    
    // Basic info section
    if (data.sun_sign) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-sun"></i> ${t.sunSign}</h3>
                <p>${data.sun_sign}</p>
            </div>
        `;
    }
    
    if (data.moon_sign && data.moon_sign !== 'unknown' && data.moon_sign !== 'अज्ञात') {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-moon"></i> ${t.moonSign}</h3>
                <p>${data.moon_sign}</p>
            </div>
        `;
    }
    
    if (data.ascendant && data.ascendant !== 'unknown' && data.ascendant !== 'अज्ञात') {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-arrow-up"></i> ${t.ascendant}</h3>
                <p>${data.ascendant}</p>
            </div>
        `;
    }
    
    // Strengths
    if (data.strengths && data.strengths.length > 0) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-star"></i> ${t.yourStrengths}</h3>
                <ul class="insight-list">
                    ${data.strengths.map(strength => `<li>${strength}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Challenges
    if (data.challenges && data.challenges.length > 0) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-mountain"></i> ${t.yourChallenges}</h3>
                <ul class="insight-list">
                    ${data.challenges.map(challenge => `<li>${challenge}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Career suggestion
    if (data.career_suggestion) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-briefcase"></i> ${t.careerSuggestion}</h3>
                <p>${data.career_suggestion}</p>
            </div>
        `;
    }
    
    // Recommended gems
    if (data.recommended_gems && data.recommended_gems.length > 0) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-gem"></i> ${t.recommendedGems}</h3>
                <ul class="insight-list">
                    ${data.recommended_gems.map(gem => `<li>${gem}</li>`).join('')}
                </ul>
            </div>
        `;
    }
    
    // Daily affirmation
    if (data.short_affirmation) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-heart"></i> ${t.affirmation}</h3>
                <p><em>"${data.short_affirmation}"</em></p>
            </div>
        `;
    }
    
    // Narrative
    if (narrative) {
        html += `
            <div class="insight-section">
                <h3><i class="fas fa-scroll"></i> Detailed Reading</h3>
                <p>${narrative.replace(/\n/g, '<br>')}</p>
            </div>
        `;
    }
    
    container.innerHTML = html;
}

// Chat functionality
async function sendChatMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Clear input
    input.value = '';
    
    // Add user message to chat
    addChatMessage(message, 'user');
    
    // Show typing indicator
    const typingId = addTypingIndicator();
    
    try {
        // Send to API
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                question: message,
                user_data: userData,
                language: currentLanguage
            })
        });
        
        const result = await response.json();
        
        // Remove typing indicator
        removeTypingIndicator(typingId);
        
        if (result.success) {
            addChatMessage(result.response, 'assistant');
        } else {
            throw new Error(result.error);
        }
    } catch (error) {
        console.error('Error sending message:', error);
        removeTypingIndicator(typingId);
        addChatMessage(translations[currentLanguage].errorOccurred, 'assistant');
    }
}

function addChatMessage(message, sender) {
    const container = document.getElementById('chatMessages');
    if (!container) return;
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${sender}`;
    
    if (sender === 'user') {
        messageDiv.innerHTML = `
            <div class="message-content user-message">
                <p>${message}</p>
            </div>
        `;
    } else {
        messageDiv.innerHTML = `
            <div class="message-content assistant-message">
                <div class="assistant-avatar">
                    <i class="fas fa-robot"></i>
                </div>
                <div class="message-text">
                    <p>${message.replace(/\n/g, '<br>')}</p>
                </div>
            </div>
        `;
    }
    
    container.appendChild(messageDiv);
    container.scrollTop = container.scrollHeight;
}

function addTypingIndicator() {
    const container = document.getElementById('chatMessages');
    if (!container) return null;
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'chat-message typing-indicator-message';
    typingDiv.innerHTML = `
        <div class="message-content assistant-message">
            <div class="assistant-avatar">
                <i class="fas fa-robot"></i>
            </div>
            <div class="message-text">
                <div class="typing-indicator">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
            </div>
        </div>
    `;
    
    container.appendChild(typingDiv);
    container.scrollTop = container.scrollHeight;
    
    return typingDiv;
}

function removeTypingIndicator(indicator) {
    if (indicator && indicator.parentNode) {
        indicator.parentNode.removeChild(indicator);
    }
}

// Loading functionality
function showLoading() {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.classList.add('active');
    }
    
    // Update loading message
    const loadingMessage = document.getElementById('loadingMessage');
    if (loadingMessage) {
        loadingMessage.textContent = translations[currentLanguage].loadingMessage;
    }
}

function hideLoading() {
    const overlay = document.getElementById('loadingOverlay');
    if (overlay) {
        overlay.classList.remove('active');
    }
}

// CSS for chat messages
const chatStyles = `
.chat-message {
    margin-bottom: 1rem;
    animation: slideIn 0.3s ease-out;
}

.message-content {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
}

.user-message {
    justify-content: flex-end;
}

.user-message .message-content {
    background: linear-gradient(135deg, #ffd700 0%, #ffed4a 100%);
    color: #1a1a1a;
    padding: 1rem 1.5rem;
    border-radius: 20px 20px 5px 20px;
    max-width: 70%;
    font-weight: 500;
}

.assistant-message {
    justify-content: flex-start;
}

.assistant-avatar {
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: linear-gradient(135deg, #ffd700 0%, #ffed4a 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    color: #1a1a1a;
    flex-shrink: 0;
}

.message-text {
    background: #2d2d2d;
    color: #ffffff;
    padding: 1rem 1.5rem;
    border-radius: 20px 20px 20px 5px;
    max-width: 70%;
    border: 1px solid #404040;
}

.message-text p {
    margin: 0;
    line-height: 1.5;
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
`;

// Inject chat styles
const styleSheet = document.createElement('style');
styleSheet.textContent = chatStyles;
document.head.appendChild(styleSheet);