# ARTISTRY | Art Gallery & Commission Platform

A modern, elegant, and responsive art gallery website built with **Django**. ARTISTRY is designed for a professional charcoal and hyperrealistic artist to showcase artworks, introduce the artist, and receive custom artwork commission requests online.

---

## Overview

ARTISTRY provides a dedicated online space for artists to present their work and connect with potential customers.

The platform combines a minimalist dark aesthetic with a gallery-focused layout, allowing visitors to explore artworks, view individual artwork details, learn about the artist, and submit custom commission requests.

The project is built with Django and follows a modular application structure, making it easier to maintain and extend with future features.

## Features

### Public Website
- Responsive and modern user interface.
- RTL layout and Persian language support.
- Dedicated homepage with featured artworks.
- Artwork gallery with category-based filtering.
- Individual artwork detail pages.
- Artist introduction and biography page.
- Contact information page.
- Custom artwork commission request form.

### Artwork Management
- Create, update, and manage artwork categories.
- Add and manage artworks through Django Admin.
- Upload artwork images.
- Set artwork prices and availability status.
- Mark selected artworks as featured.
- Organize artwork collections by category.

### Commission Requests
- Online custom artwork request submission.
- Customer information and contact details.
- Optional reference image upload.
- Optional budget specification.
- Request status management through Django Admin.
- Server-side form validation.
- Mobile number validation.
- Image format and file size validation.

### Admin Dashboard
- Django's built-in administration interface.
- Manage artworks and categories.
- Manage uploaded artwork images.
- Review commission requests.
- Update commission request statuses.
- Search and filter records.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| Bootstrap | Frontend toolkit, where applicable |
| SQLite | Local development database |
| PostgreSQL | Production database |
| Pillow | Image processing and validation |
| Git & GitHub | Version control |

---

## Project Structure

```text
ArtGallery/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── core/
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       └── core/
│           ├── home.html
│           ├── about.html
│           └── contact.html
│
├── artworks/
│   ├── models.py
│   ├── views.py
│   ├── admin.py
│   ├── urls.py
│   └── templates/
│       └── artworks/
│           ├── gallery.html
│           └── artwork_detail.html
│
├── orders/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── admin.py
│   └── templates/
│       └── orders/
│           ├── commission_form.html
│           └── commission_success.html
│
├── templates/
│   └── _base.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│
├── media/
├── manage.py
├── Pipfile
├── Pipfile.lock
└── README.md
```

---

## Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/realhesam04/ArtGallery.git
cd ArtGallery
```

### 2. Install Dependencies

This project uses Pipenv for dependency management.

```bash
pip install pipenv
pipenv install
```

### 3. Activate the Virtual Environment

```bash
pipenv shell
```

### 4. Configure Environment Variables

Create a `.env` file in the project root and configure the required environment variables according to your Django settings.

Example:

```env
SECRET_KEY=your-secret-key
DEBUG=True
```

**Important:** Never commit your `.env` file or expose your production secret key.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

Admin dashboard:

```text
http://127.0.0.1:8000/admin/
```

---

## Main Application Routes

| Page | URL |
|---|---|
| Homepage | `/` |
| Artwork Gallery | `/gallery/` |
| Artist Information | `/about/` |
| Contact | `/contact/` |
| Commission Request | `/commission/` |
| Admin Dashboard | `/admin/` |

---

## Database Models

The project currently includes three main models for artwork management and customer requests.

### Category
Stores artwork categories and their descriptions.

### Artwork
Stores artwork information, including:
- Title and description
- Category
- Price
- Availability status
- Featured artwork setting
- Creation and update timestamps

### ArtworkImage
Stores images associated with artworks.

### CommissionRequest
Stores custom artwork requests, including:
- Customer name and contact details
- Request description
- Optional reference image
- Optional budget
- Request status
- Creation and update timestamps

---

## Design & User Experience

The visual identity of ARTISTRY is inspired by premium art galleries and contemporary portfolio websites.

Key design elements include:

- Dark and minimal color palette.
- Warm gold accent colors.
- Persian typography using Estedad.
- English typography using Playfair Display.
- RTL layout for Persian content.
- Responsive layouts for different screen sizes.
- Artwork-focused image presentation.

---

## Project Status

[<mark>Development / Portfolio Demo</mark>](https://artgallery-beeu.onrender.com/)

The project is currently developed as a portfolio demonstration and can be extended based on the artist's requirements.

**Demo Content Notice:** Some artwork images and visual assets used in this project are sample materials. They are intended for demonstration purposes and should be replaced with the artist's actual works and approved content before public business use.

---

## Future Improvements

Potential features for future development include:

- Online artwork purchasing and payment integration.
- Order tracking and customer notifications.
- Advanced artwork search and filtering.
- Artist class registration.
- Class scheduling and management.
- Customer accounts and order history.
- Improved security and production deployment configuration.

---

## Developer

**Developed by:** Hesamoddin Ehsani Moghadam

**GitHub:** [@realhesam04](https://github.com/realhesam04)

---

## License

This project is currently maintained as a portfolio and demonstration project. All rights to the original artwork, photographs, and brand assets belong to their respective owners.

Please contact the developer before reusing or redistributing the project's source code or assets.
