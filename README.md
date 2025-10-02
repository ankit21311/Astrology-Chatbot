# AstroVaani - AI Astrologer

A modern, minimalist web application that provides personalized astrological readings using Google's Gemini AI.

## Features

- **Personalized Astrological Readings**: Get detailed natal chart interpretations
- **Modern Minimalist UI**: Clean, dark theme with purple accents and responsive design
- **Gemstone Recommendations**: Receive personalized crystal and gemstone suggestions
- **Mobile Responsive**: Works perfectly on all devices
- **Real-time Results**: Get your reading instantly
- **Secure**: Your personal information is protected
- **Multi-language**: Available in English and Hindi

## Screenshots

The application features a modern minimalist interface with:

- Dark theme with purple accent colors
- Clean, centered layout
- Smooth animations and transitions
- Modern card-based design
- Interactive form elements
- Beautiful result displays
- Chat-like conversation interface

## Installation

### Local Development

1. **Clone or download the project files**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your environment:**
   - The app uses a pre-configured Gemini API key
   - No additional setup required for local testing

4. **Run the application:**
   ```bash
   python app.py
   ```

5. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

### Production Deployment

#### Deploy to Heroku

1. **Install Heroku CLI** and login to your account

2. **Create a new Heroku app:**
   ```bash
   heroku create your-app-name
   ```

3. **Deploy:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   heroku git:remote -a your-app-name
   git push heroku main
   ```

4. **Your app will be available at:**
   ```
   https://your-app-name.herokuapp.com
   ```

#### Deploy to Railway

1. **Connect your GitHub repository to Railway**
2. **Railway will automatically detect the Flask app**
3. **Deploy with one click**

#### Deploy to Render

1. **Connect your GitHub repository to Render**
2. **Create a new Web Service**
3. **Use the following settings:**
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

## Usage

1. **Select Your Language:**
    - Choose between English and Hindi
    - Modern language selection interface

2. **Enter Your Information:**
   - Full name
   - Date of birth (required)
   - Time of birth (optional, for more accurate readings)
   - Place of birth (optional)

3. **Get Your Reading:**
   - Click "Get My Reading"
   - Beautiful loading animation
   - Receive your personalized astrological interpretation

4. **Explore Your Results:**
   - View your sun, moon, and ascendant signs
   - Discover your strengths and growth areas
   - Get career suggestions
   - Receive gemstone recommendations
   - Read your detailed narrative interpretation

5. **Continue the Conversation:**
    - Start a chat conversation
    - Ask follow-up questions about your reading
    - Get personalized responses

## Technology Stack

- **Backend:** Flask (Python)
- **AI:** Google Gemini API
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Modern CSS with dark theme and purple accents
- **Animations:** CSS animations and JavaScript
- **Typography:** System fonts for better performance
- **Deployment:** Ready for Heroku, Railway, Render, or any Python hosting platform

## Features in Detail

### **Modern Design**

- Dark theme with purple (#8b5cf6) accent colors
- Clean, minimalist interface
- Smooth transitions and hover effects
- Card-based layout with subtle shadows
- Mobile-responsive design
- Modern typography using system fonts

### **AI-Powered Readings**
- Uses Google's advanced Gemini AI model
- Generates personalized astrological interpretations
- Provides structured JSON data and narrative text
- Handles missing information gracefully
- Multi-language support (English/Hindi)

### **User Experience**

- Intuitive step-by-step interface
- Interactive form with validation
- Modern notification system
- Loading animations with status updates
- Beautiful result presentation
- Chat interface for follow-up questions
- Error handling with friendly messages

### **Production Ready**
- Optimized for deployment
- Environment variable support
- Error handling and logging
- Security best practices
- Scalable architecture
- Modern responsive design

## API Endpoints

- `GET /` - Main application page
- `GET /about` - About page
- `GET /contact` - Contact page
- `POST /api/reading` - Generate astrological reading
- `POST /api/chat` - Handle chat conversations

## Design System

### Colors

- **Background:** `#1a1b23` (Dark)
- **Secondary Background:** `#25262d`
- **Accent:** `#8b5cf6` (Purple)
- **Text Primary:** `#ffffff`
- **Text Secondary:** `#9ca3af`
- **Border:** `#333440`

### Typography

- **Font Family:** System fonts (-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto)
- **Headings:** 600-700 weight
- **Body:** 400-500 weight

## Customization

You can easily customize the application:

1. **Colors and Theme:** Edit `static/css/style.css`
2. **AI Prompts:** Modify the `build_prompt()` function in `app.py`
3. **Form Fields:** Update the HTML templates
4. **API Integration:** Replace with your preferred AI service
5. **Styling:** Modify CSS variables for quick theme changes

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions:
- Create an issue in the repository
- Contact through the app's contact page

## Acknowledgments

- Google Gemini AI for powering the astrological interpretations
- Font Awesome for beautiful icons
- Modern CSS techniques for the clean design
- All the open source libraries that make this possible

---

**Made with and modern design principles**