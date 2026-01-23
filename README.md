# IHATESPEECH Website 🎵

A Django-based website for the musician artist IHATESPEECH. This project showcases music tracks, events, gallery, and merchandise for the artist.

## 🎯 Features

- **Music Tracks**: Display featured tracks with Spotify integration
- **Event Management**: Showcase upcoming concerts and performances
- **Gallery**: Photo gallery from concerts and photoshoots
- **Merchandise Store**: Display available merchandise items
- **Contact Form**: Allow visitors to send messages
- **Newsletter**: Email subscription system
- **Admin Panel**: Full Django admin interface for content management

## 🛠️ Tech Stack

- **Backend**: Django 6.0.1
- **Database**: SQLite3
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with AOS (Animate On Scroll) animations
- **Language**: Python 58.8%, CSS 21.1%, HTML 14.8%, JavaScript 5.3%

## 📁 Project Structure

```
ihatespeech_website/
├── ihatespeech/              # Main Django project
│   ├── ihatespeech/          # Project settings
│   │   ├── settings.py       # Django settings
│   │   ├── urls.py           # URL configuration
│   │   ├── wsgi.py           # WSGI configuration
│   │   └── asgi.py           # ASGI configuration
│   ├── main/                 # Main application
│   │   ├── models.py         # Database models (Track, Event, Gallery, etc.)
│   │   ├── views.py          # View functions
│   │   ├── admin.py          # Admin panel configuration
│   │   ├── urls.py           # App URL patterns
│   │   └── templates/        # HTML templates
│   └── manage.py             # Django management script
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/noxe-git/ihatespeech_website.git
cd ihatespeech_website
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Navigate to the Django project directory:
```bash
cd ihatespeech
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create a superuser (for admin access):
```bash
python manage.py createsuperuser
```

7. Run the development server:
```bash
python manage.py runserver
```

8. Open your browser and visit `http://127.0.0.1:8000/`

## 🔑 Admin Panel

Access the admin panel at `http://127.0.0.1:8000/admin/` to manage:
- Music tracks
- Events and concerts
- Gallery images
- Contact messages
- Newsletter subscribers
- Merchandise items

## 📦 Models

### Track
Music tracks with Spotify embed integration

### Event
Upcoming concerts and performances with ticket information

### GalleryImage
Photos from concerts and photoshoots

### ContactMessage
Messages from visitors through the contact form

### NewsletterSubscriber
Email subscribers for the newsletter

### MerchItem
Merchandise items available for purchase

## 🎨 Features in Detail

- **Responsive Design**: Fully responsive layout with adaptive CSS
- **Animations**: Smooth scroll animations using AOS library
- **Spotify Integration**: Embedded Spotify players for music tracks
- **Image Management**: Gallery system with visibility controls
- **Event Management**: Full event details with poster images and ticket links

## 🔒 Security Notes

⚠️ **Important**: This project contains a hardcoded SECRET_KEY in settings.py. For production:
- Generate a new SECRET_KEY
- Store it in environment variables
- Set DEBUG = False
- Configure ALLOWED_HOSTS properly

## 📝 License

This project is private. All rights reserved.

## 👤 Author

**IHATESPEECH**
- Website: [ihatespeech website]
- YouTube: [@hatespeechmusic](https://www.youtube.com/@hatespeechmusic)

## 🤝 Contributing

This is a private project. Contributions are not currently accepted.

---

Made with ❤️ for Ukrainian music 🇺🇦