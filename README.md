# Workshop Registration System

A beautiful and modern Flask web application for workshop registration with multiple payment options.

## Features

### 🎨 **Beautiful UI Design**
- Modern gradient backgrounds with blue and green colors
- Responsive design that works on all devices
- Interactive animations and hover effects
- Font Awesome icons for better visual appeal

### 👥 **User Management**
- User registration with comprehensive form validation
- Secure login system with session management
- Branch selection (Computer Science, IT, Electronics, etc.)
- Workshop selection with visual radio buttons

### 💳 **Multiple Payment Methods**
- **Credit/Debit Card** - Traditional card payments
- **Net Banking** - Direct bank transfers
- **UPI** - Quick UPI payments
- **QR Code** - Scan and pay functionality

### 🛠 **Technical Features**
- SQLite database for data persistence
- Flask-SQLAlchemy for database operations
- Session-based authentication
- Form validation and error handling
- Responsive CSS with modern animations

## Installation & Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd registration
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to `http://localhost:5000`
   - The application will redirect to the registration page

## Usage

### Registration Process
1. Fill out the registration form with:
   - Full Name
   - Mobile Number (10 digits)
   - Email Address
   - Branch Selection
   - Workshop Selection (AI Basics, Web Development, Data Science, Mobile Development)
   - Password

2. After registration, you'll be redirected to the payment page

### Payment Process
1. Choose your preferred payment method
2. Fill in the required payment details
3. Complete the payment to finish registration

### Login
- Use your registered email and password to login
- Access payment page after successful login

## File Structure

```
registration/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── payment.html      # Payment page
│   └── success.html      # Success page
├── static/               # Static files
│   └── style.css         # CSS styling
└── instance/             # Database
    └── users.db          # SQLite database
```

## Technologies Used

- **Backend**: Flask, SQLAlchemy
- **Frontend**: HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Icons**: Font Awesome
- **Styling**: Custom CSS with gradients and animations

## Features in Detail

### Registration Page
- Interactive workshop selection with visual feedback
- Branch dropdown with multiple options
- Form validation with HTML5 patterns
- Beautiful gradient design with animations

### Login Page
- Clean and modern design
- Flash message support for error handling
- Responsive layout

### Payment Page
- Four different payment methods
- Dynamic form fields based on payment method selection
- Interactive payment method selection
- QR code display for QR payments

### Success Page
- Celebration animation
- Next steps guidance
- Action buttons for further navigation

## Customization

### Colors
The application uses a blue and green color scheme:
- Primary Blue: `#4facfe`
- Secondary Blue: `#00f2fe`
- Primary Green: `#43e97b`
- Secondary Green: `#38d9a9`

### Adding New Workshops
Edit the `templates/register.html` file to add new workshop options in the workshop selection section.

### Adding New Payment Methods
1. Add new payment method option in `templates/payment.html`
2. Add corresponding form fields
3. Update the JavaScript to handle the new method

## Database Schema

The `User` table includes:
- `id` - Primary key
- `name` - User's full name
- `mobile` - Mobile number
- `email` - Email address (unique)
- `password` - User password
- `workshop` - Selected workshop
- `branch` - User's branch/field

## Security Notes

- Passwords are stored in plain text (consider hashing for production)
- No CSRF protection implemented (add for production)
- Session management is basic (enhance for production)

## License

This project is open source and available under the MIT License.
