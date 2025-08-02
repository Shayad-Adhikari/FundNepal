# FundNepal - Crowdfunding Platform

A fully functional crowdfunding web platform built with Python and Django, similar to GoFundMe, specifically designed for Nepal.

## 🚀 Features

### 👥 User Authentication
- **User Registration**: Register as donor or fundraiser
- **Login/Logout**: Secure authentication system
- **Password Reset**: Email-based password recovery
- **Profile Management**: Avatar, bio, location, and user type

### 📣 Campaign Management
- **Create Campaigns**: Title, description, category, target amount, cover image
- **Categories**: Medical, Education, Disaster Relief, Community Development, Environment, Animal Welfare
- **Location Support**: Nepal districts (Kathmandu, Pokhara, Biratnagar, etc.)
- **Campaign Updates**: Add progress updates and photos
- **Edit/Delete**: Manage your own campaigns
- **Status Tracking**: Active, Completed, Paused, Cancelled

### 💸 Donations
- **Khalti Payment Gateway**: Integrated Nepali digital payment system
- **Anonymous Donations**: Option to donate anonymously
- **Donor Messages**: Leave messages with donations
- **Transaction Tracking**: Unique transaction IDs with Khalti verification
- **Donation History**: Track all donations
- **Nepali Currency**: All amounts displayed in Nepali Rupees (₹)

### 🔍 Browsing & Search
- **Homepage**: Featured, trending, and recent campaigns
- **Advanced Search**: Filter by category, location, keywords
- **Sorting Options**: Newest, oldest, trending, target amount
- **Pagination**: Browse through large numbers of campaigns

### 📊 Admin Dashboard
- **Django Admin**: Full admin interface
- **User Management**: Manage users and profiles
- **Campaign Management**: Feature, trend, and moderate campaigns
- **Donation Tracking**: View all donations and statistics
- **Site Statistics**: Total donations, campaigns, users

## 🛠️ Tech Stack

- **Backend**: Python 3.x, Django 5.2.4
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Forms**: Django Crispy Forms with Bootstrap 5
- **Images**: Pillow for image processing
- **Authentication**: Django's built-in auth system
- **Payment**: Khalti digital wallet integration
- **HTTP Requests**: Requests library for API calls

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd FundNepal
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

### 7. Access the Application
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
FundNepal/
├── accounts/                 # User authentication & profiles
│   ├── models.py            # UserProfile model
│   ├── views.py             # Registration, profile views
│   ├── forms.py             # User forms
│   └── admin.py             # Admin configuration
├── campaigns/               # Campaign management
│   ├── models.py            # Campaign, CampaignUpdate models
│   ├── views.py             # Campaign CRUD operations
│   ├── forms.py             # Campaign forms
│   └── admin.py             # Admin configuration
├── donations/               # Donation processing
│   ├── models.py            # Donation model
│   ├── views.py             # Donation views
│   ├── forms.py             # Donation forms
│   └── admin.py             # Admin configuration
├── templates/               # HTML templates
│   ├── base.html            # Base template
│   ├── accounts/            # User templates
│   ├── campaigns/           # Campaign templates
│   └── donations/           # Donation templates
├── static/                  # Static files (CSS, JS, images)
├── media/                   # User uploaded files
├── fundnepal/              # Django project settings
├── manage.py               # Django management script
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🎯 Key Features Explained

### User Types
- **Donor**: Can browse campaigns and make donations
- **Fundraiser**: Can create and manage campaigns

### Campaign Categories
- Medical: Healthcare and medical expenses
- Education: School fees, books, educational programs
- Disaster Relief: Emergency response and recovery
- Community Development: Local community projects
- Environment: Environmental conservation
- Animal Welfare: Animal rescue and care
- Other: Miscellaneous causes

### Nepal Locations
- Kathmandu, Lalitpur, Bhaktapur,Chitwan
- Pokhara, Biratnagar, Birgunj
- Dharan, Butwal, Nepalgunj, Dhangadhi
- Other locations

### Donation Features
- **Anonymous Donations**: Hide donor identity
- **Custom Messages**: Leave personal messages
- **Quick Amount Buttons**: ₹1,000, ₹2,500, ₹5,000, ₹10,000, ₹25,000
- **Transaction Tracking**: Unique IDs for each donation
- **Khalti Integration**: Secure Nepali digital payment processing

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Database Configuration
For production, update `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'fundnepal_db',
        'USER': 'your_username',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🙏 Acknowledgments

- Django community for the excellent framework
- Bootstrap team for the responsive UI components
- Font Awesome for the beautiful icons
- All contributors and supporters

---

**Made with ❤️ for Nepal** 