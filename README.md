# 🎨 LL Studios - AI Image Generation

A modern, mobile-friendly AI image generation web application with a sleek SaaS-like interface.

## ✨ Features

- **AI-Powered Image Generation** - Create stunning images with advanced AI models
- **Modern UI/UX** - Beautiful dark gradient design with glass morphism effects
- **Mobile-First Design** - Optimized for mobile devices with ChatGPT-like interface
- **Responsive Layout** - Works perfectly on desktop, tablet, and mobile
- **Real-time Generation** - Instant image creation with loading animations
- **Download & Share** - Easy image downloading and URL sharing
- **Credit System** - Track and manage your AI generation credits

## 🚀 Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Styling**: Tailwind CSS
- **Fonts**: Google Fonts (Inter, Poppins)
- **Deployment**: Gunicorn WSGI Server

## 📱 Mobile Features

- **Hamburger Menu** - Slide-out navigation sidebar
- **Touch-Optimized** - Large touch targets and smooth interactions
- **ChatGPT-like Interface** - Familiar mobile chat experience
- **Auto-resizing Input** - Dynamic textarea that grows with content
- **Compact Cards** - Mobile-optimized image display

## 🎯 Getting Started

### Prerequisites

- Python 3.7+
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ll-studios.git
   cd ll-studios
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the root directory:
   ```env
   API_KEY=your_ai_api_key_here
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   Navigate to `http://localhost:5000`

## 🌐 Deployment

### Heroku Deployment

1. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

2. **Set environment variables**
   ```bash
   heroku config:set API_KEY=your_ai_api_key_here
   ```

3. **Deploy**
   ```bash
   git push heroku main
   ```

### Other Platforms

The app includes:
- `Procfile` for Heroku deployment
- `requirements.txt` for dependency management
- Production-ready Gunicorn configuration

## 📁 Project Structure

```
ll-studios/
├── app.py                 # Main Flask application
├── imagfreegen.py         # Image generation logic
├── templates/
│   └── index.html        # Main UI template
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment config
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

## 🎨 UI Components

- **Glass Morphism Effects** - Modern translucent design elements
- **Gradient Backgrounds** - Dynamic color transitions
- **Smooth Animations** - CSS transitions and hover effects
- **Responsive Grid** - Adaptive layout for all screen sizes
- **Loading States** - Beautiful loading animations
- **Toast Notifications** - User feedback system

## 🔧 Configuration

### Environment Variables

- `API_KEY` - Your AI service API key
- `DEBUG` - Enable debug mode (optional)
- `PORT` - Server port (default: 5000)

### Customization

- Modify `templates/index.html` for UI changes
- Update `imagfreegen.py` for AI model configuration
- Adjust CSS in the HTML file for styling changes

## 📱 Mobile Optimization

- **Viewport Meta Tag** - Proper mobile scaling
- **Touch-Friendly Buttons** - Minimum 44px touch targets
- **Responsive Typography** - Scalable text sizes
- **Optimized Images** - Efficient loading and display
- **Smooth Scrolling** - Native-like mobile experience

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **AI Models** - Powered by advanced AI image generation APIs
- **Design Inspiration** - Modern SaaS and mobile app design patterns
- **Open Source** - Built with amazing open-source technologies

---

**Made with ❤️ by LL Studios** 