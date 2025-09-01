# PetStore - Your Perfect Pet Companion

A modern, full-featured pet adoption web application built with Django, featuring a beautiful frontend, RESTful APIs, and Google OAuth authentication.

## Features

- 🏠 **Beautiful Homepage** - Features wallpaper.png background with explore pets option
- 🔐 **Authentication** - Google OAuth integration with JWT tokens
- 🐕 **Pet Categories** - Dogs, Cats, and Rabbits with random pricing
- 🛒 **Shopping Cart** - Add pets to cart with quantity management
- 💳 **Checkout System** - Complete payment and shipping information
- 📱 **Responsive Design** - Modern UI that works on all devices
- 🎨 **Theme Support** - Light/dark theme toggle
- 🔍 **Search & Filter** - Find pets by category and breed
- 📊 **Admin Panel** - Full Django admin interface for management

## Technology Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API development
- **SQLite3** - Database (easily switchable to PostgreSQL/MySQL)
- **JWT Authentication** - Secure token-based auth
- **Google OAuth** - Social authentication via django-allauth

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with Flexbox/Grid
- **JavaScript (ES6+)** - Interactive functionality
- **Font Awesome** - Beautiful icons
- **Google Fonts** - Typography

## Project Structure

```
petstore/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── petstore/                # Main project settings
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   ├── wsgi.py             # WSGI configuration
│   └── asgi.py             # ASGI configuration
├── pets/                    # Main app
│   ├── __init__.py
│   ├── models.py            # Database models
│   ├── views.py             # Views and API endpoints
│   ├── serializers.py       # REST API serializers
│   ├── urls.py             # App URL routing
│   ├── admin.py            # Admin interface
│   └── management/         # Custom management commands
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   └── pets/               # Pet-specific templates
├── static/                  # Static files
│   ├── css/                # Stylesheets
│   └── js/                 # JavaScript files
├── media/                   # User-uploaded files
│   ├── wallpaper.png       # Homepage background
│   ├── logo.png            # Site logo
│   ├── dogs/               # Dog images
│   ├── cats/               # Cat images
│   └── rabbits/            # Rabbit images
└── README.md               # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)
- Git

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd petstore
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Environment Configuration
Create a `.env` file in the root directory:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

### Step 5: Database Setup
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 7: Populate Sample Data
```bash
python manage.py populate_pets
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to see your application!

## Google OAuth Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google+ API
4. Go to Credentials → Create Credentials → OAuth 2.0 Client ID
5. Add authorized redirect URIs:
   - `http://localhost:8000/accounts/google/login/callback/`
   - `http://127.0.0.1:8000/accounts/google/login/callback/`
6. Copy Client ID and Client Secret to your `.env` file

## API Endpoints

### Authentication
- `POST /api/auth/` - Login/Logout

### Pets
- `GET /api/pets/` - List all pets
- `GET /api/pets/{id}/` - Get pet details
- `GET /api/pets/?category=dogs` - Filter by category

### Categories
- `GET /api/categories/` - List all categories
- `GET /api/categories/{id}/` - Get category details

### Cart
- `GET /api/cart/my_cart/` - Get user's cart
- `POST /api/cart/add_item/` - Add pet to cart
- `POST /api/cart/remove_item/` - Remove pet from cart

### Orders
- `GET /api/orders/` - List user's orders
- `POST /api/orders/` - Create new order

## Usage

### For Users
1. **Browse Pets** - Visit the homepage to see featured pets
2. **Explore Categories** - Click "Explore Pets" to browse by category
3. **View Details** - Click on any pet to see detailed information
4. **Add to Cart** - Login and add pets to your shopping cart
5. **Checkout** - Complete the adoption process with payment

### For Administrators
1. **Access Admin** - Visit `/admin/` and login with superuser credentials
2. **Manage Pets** - Add, edit, or remove pets from the system
3. **Manage Categories** - Organize pets into categories
4. **View Orders** - Monitor pet adoptions and customer information

## Customization

### Adding New Pet Categories
1. Add category to `pets/models.py`
2. Update the management command in `populate_pets.py`
3. Add category images to `media/categories/`

### Styling Changes
- Main styles: `static/css/style.css`
- Component-specific styles in template files
- JavaScript functionality: `static/js/main.js`

### Adding New Features
- Views: `pets/views.py`
- URLs: `pets/urls.py`
- Templates: `templates/pets/`

## Deployment

### Production Settings
1. Set `DEBUG=False` in `.env`
2. Configure production database (PostgreSQL recommended)
3. Set up static file serving (nginx + gunicorn)
4. Configure HTTPS with SSL certificates
5. Set up proper `SECRET_KEY`

### Environment Variables
```env
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@host:port/dbname
GOOGLE_CLIENT_ID=your-production-google-client-id
GOOGLE_CLIENT_SECRET=your-production-google-client-secret
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Email: info@petstore.com
- Documentation: [Link to docs]
- Issues: [GitHub Issues]

## Acknowledgments

- Django community for the excellent framework
- Font Awesome for beautiful icons
- Google Fonts for typography
- All contributors and supporters

---

**Made with ❤️ for pet lovers everywhere**

© 2025 koushikyerra3@2025. All rights reserved.
