<<<<<<< HEAD
# RajYogi Chatbot - AI Astrologer

A beautiful, responsive web application that provides personalized astrological readings using Google's Gemini AI.

## Features

- 🌟 **Personalized Astrological Readings**: Get detailed natal chart interpretations
- 🎨 **Beautiful Cosmic UI**: Modern, responsive design with animated starfield background
- 💎 **Gemstone Recommendations**: Receive personalized crystal and gemstone suggestions
- 📱 **Mobile Responsive**: Works perfectly on all devices
- ⚡ **Real-time Results**: Get your reading instantly
- 🔒 **Secure**: Your personal information is protected

## Screenshots

The application features a stunning cosmic interface with:
- Animated starfield background
- Smooth animations and transitions
- Modern card-based design
- Interactive form elements
- Beautiful result modals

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

1. **Enter Your Information:**
   - Full name
   - Date of birth (required)
   - Time of birth (optional, for more accurate readings)
   - Place of birth (optional)
   - Upload a photo (optional)

2. **Get Your Reading:**
   - Click "Get My Reading"
   - Watch the beautiful loading animation
   - Receive your personalized astrological interpretation

3. **Explore Your Results:**
   - View your sun, moon, and ascendant signs
   - Discover your strengths and growth areas
   - Get career suggestions
   - Receive gemstone recommendations
   - Read your detailed narrative interpretation

## Technology Stack

- **Backend:** Flask (Python)
- **AI:** Google Gemini API
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with cosmic theme
- **Animations:** CSS animations and JavaScript
- **Deployment:** Ready for Heroku, Railway, Render, or any Python hosting platform

## Features in Detail

### 🎨 **Beautiful Design**
- Cosmic-themed gradient backgrounds
- Animated starfield with twinkling effects
- Smooth transitions and hover effects
- Modern card-based layout
- Mobile-responsive design

### 🤖 **AI-Powered Readings**
- Uses Google's advanced Gemini AI model
- Generates personalized astrological interpretations
- Provides structured JSON data and narrative text
- Handles missing information gracefully

### 📱 **User Experience**
- Intuitive form with validation
- Interactive file upload
- Loading animations with status updates
- Beautiful result presentation
- Error handling with friendly messages

### 🚀 **Production Ready**
- Optimized for deployment
- Environment variable support
- Error handling and logging
- Security best practices
- Scalable architecture

## API Endpoints

- `GET /` - Main application page
- `GET /about` - About page
- `GET /contact` - Contact page
- `POST /api/reading` - Generate astrological reading

## Customization

You can easily customize the application:

1. **Colors and Theme:** Edit `static/css/style.css`
2. **AI Prompts:** Modify the `build_prompt()` function in `app.py`
3. **Form Fields:** Update the HTML templates
4. **API Integration:** Replace with your preferred AI service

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
- Google Fonts for typography
- All the open source libraries that make this possible

---

=======
# RajYogi Chatbot - AI Astrologer

A beautiful, responsive web application that provides personalized astrological readings using Google's Gemini AI.

## Features

- 🌟 **Personalized Astrological Readings**: Get detailed natal chart interpretations
- 🎨 **Beautiful Cosmic UI**: Modern, responsive design with animated starfield background
- 💎 **Gemstone Recommendations**: Receive personalized crystal and gemstone suggestions
- 📱 **Mobile Responsive**: Works perfectly on all devices
- ⚡ **Real-time Results**: Get your reading instantly
- 🔒 **Secure**: Your personal information is protected

## Screenshots

The application features a stunning cosmic interface with:
- Animated starfield background
- Smooth animations and transitions
- Modern card-based design
- Interactive form elements
- Beautiful result modals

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

1. **Enter Your Information:**
   - Full name
   - Date of birth (required)
   - Time of birth (optional, for more accurate readings)
   - Place of birth (optional)
   - Upload a photo (optional)

2. **Get Your Reading:**
   - Click "Get My Reading"
   - Watch the beautiful loading animation
   - Receive your personalized astrological interpretation

3. **Explore Your Results:**
   - View your sun, moon, and ascendant signs
   - Discover your strengths and growth areas
   - Get career suggestions
   - Receive gemstone recommendations
   - Read your detailed narrative interpretation

## Technology Stack

- **Backend:** Flask (Python)
- **AI:** Google Gemini API
- **Frontend:** HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with cosmic theme
- **Animations:** CSS animations and JavaScript
- **Deployment:** Ready for Heroku, Railway, Render, or any Python hosting platform

## Features in Detail

### 🎨 **Beautiful Design**
- Cosmic-themed gradient backgrounds
- Animated starfield with twinkling effects
- Smooth transitions and hover effects
- Modern card-based layout
- Mobile-responsive design

### 🤖 **AI-Powered Readings**
- Uses Google's advanced Gemini AI model
- Generates personalized astrological interpretations
- Provides structured JSON data and narrative text
- Handles missing information gracefully

### 📱 **User Experience**
- Intuitive form with validation
- Interactive file upload
- Loading animations with status updates
- Beautiful result presentation
- Error handling with friendly messages

### 🚀 **Production Ready**
- Optimized for deployment
- Environment variable support
- Error handling and logging
- Security best practices
- Scalable architecture

## API Endpoints

- `GET /` - Main application page
- `GET /about` - About page
- `GET /contact` - Contact page
- `POST /api/reading` - Generate astrological reading

## Customization

You can easily customize the application:

1. **Colors and Theme:** Edit `static/css/style.css`
2. **AI Prompts:** Modify the `build_prompt()` function in `app.py`
3. **Form Fields:** Update the HTML templates
4. **API Integration:** Replace with your preferred AI service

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
- Google Fonts for typography
- All the open source libraries that make this possible

---

>>>>>>> 3948e7f591193f4e9cfb0cef28dcffd685b6357a
**Made with ✨ and cosmic energy**