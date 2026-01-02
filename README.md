# 📸 Mini Social Media API

A robust RESTful API for a social networking platform, built with **Django** and **Django REST Framework (DRF)**. This project includes features like JWT authentication, image handling, following system, and a personalized news feed.

## 🚀 Features

- **🔐 Authentication:** Secure JWT Authentication (Access & Refresh tokens).
- **👤 User Management:** Custom user model with profile capabilities.
- **🤝 Social Graph:** Follow/Unfollow system (Many-to-Many relationships).
- **📝 Content:** Create, Edit, and Delete posts with **Image Uploads**.
- **📰 Personalized Feed:** Retrieve posts specifically from followed users.
- **🛡️ Permissions:** Object-level permissions (IsOwnerOrReadOnly) for security.
- **📃 Documentation:** Interactive API documentation via **Swagger/OpenAPI**.

## 🛠️ Tech Stack

- **Backend:** Python, Django 5, Django REST Framework.
- **Auth:** SimpleJWT.
- **Database:** SQLite (Development) / PostgreSQL (Production ready).
- **Documentation:** drf-spectacular (Swagger UI).
- **Media Handling:** Pillow.

---

## 📦 Installation & Setup

Follow these steps to set up the project locally.

### 1. Clone the repository
```bash
git clone [https://github.com/your-username/mini-social-media.git](https://github.com/your-username/mini-social-media.git)
cd mini-social-media
