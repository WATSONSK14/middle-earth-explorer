# 🏔️ Middle-earth Explorer

> A Flask-powered web application that lets you explore J.R.R. Tolkien's Middle-earth universe — movies, characters, books, and iconic quotes — all powered by [The One API](https://the-one-api.dev/).

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.x-000000?style=for-the-badge&logo=flask&logoColor=white)
![The One API](https://img.shields.io/badge/The_One_API-v2-c9a227?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🎬 **Movies** | Browse all Lord of the Rings & Hobbit films with runtime, budget, box office, Oscar stats & Rotten Tomatoes scores |
| 🧝 **Characters** | Paginated character directory (933+ entries) with search-by-name filtering |
| 📖 **Books** | Explore Tolkien's books and drill into individual chapters |
| 💬 **Quotes** | Browse all quotes organized by movie and character, with individual detail pages |
| 🎲 **Random Quote** | Get an inspiring random quote from the LOTR universe with one click |
| 🔍 **Search** | Instantly search characters by name across the entire database |
| 📄 **Pagination** | Navigate through large datasets with intuitive page controls |

---

## � Screenshots

<div align="center">

### 🏠 Home Page
<img src="screenshots/home.png" alt="Home Page" width="800"/>

<br/><br/>

### 🧝 Characters
<img src="screenshots/characters.png" alt="Character Detail Page" width="800"/>

<br/><br/>

### 🎬 Quotes
<img src="screenshots/quotes.png" alt="Movies Page" width="800"/>

<br/><br/>


### 💬 Random Quote
<img src="screenshots/random_quote.png" alt="Random Quote Page" width="800"/>

</div>

---

## �🖥️ Pages Overview

### Home
Clean landing page with navigation to all sections.

### Movies `/movies`
Grid layout of all films. Click any title to view its detail page with stats like runtime, budget, box office revenue, Academy Award nominations/wins, and Rotten Tomatoes score. Each movie also links to its associated quotes.

### Characters `/characters`
Searchable, paginated grid of 933+ characters. Each card links to a detail page showing race, gender, birth/death dates, realm, spouse, and a wiki link. Characters with quotes link to a dedicated quotes sub-page.

### Books `/books`
List of Tolkien's published works. Click a book to view its chapter listing.

### Quotes `/quotes`
All quotes grouped by movie, then by character. Each quote links to a detail view with full character and movie context.

### Random Quote `/quotes/random`
Displays a random quote with the speaking character and source movie. One-click refresh for a new quote.

---

## 🛠️ Tech Stack

- **Backend:** [Flask](https://flask.palletsprojects.com/) — lightweight Python web framework
- **Templating:** [Jinja2](https://jinja.palletsprojects.com/) — server-side HTML rendering
- **HTTP Client:** [Requests](https://docs.python-requests.org/) — API communication
- **Config:** [python-dotenv](https://pypi.org/project/python-dotenv/) — environment variable management
- **API:** [The One API v2](https://the-one-api.dev/) — Lord of the Rings data source
- **Styling:** Custom CSS with dark theme, golden accent colors, and responsive grid layouts

---

## 📁 Project Structure

```
middle-earth-explorer/
├── main.py                  # Flask app entry point & blueprint registration
├── config.py                # App configuration (dev/prod) via environment vars
├── .env                     # Environment variables (API key, secret key)
│
├── services/
│   └── api_service.py       # Centralized API client with caching & error handling
│
├── routes/
│   ├── movies.py            # Movie list, detail & quotes routes
│   ├── characters.py        # Character list, detail & quotes routes
│   ├── quotes.py            # Quotes list, detail & random quote routes
│   └── books.py             # Book list & chapter detail routes
│
├── templates/
│   ├── base.html            # Shared layout (navbar, footer, CSS)
│   ├── home.html            # Landing page
│   ├── movies.html          # Movie grid
│   ├── movie_detail.html    # Single movie stats
│   ├── movies_quote.html    # Quotes for a specific movie
│   ├── characters.html      # Character grid with search & pagination
│   ├── character_detail.html# Single character profile
│   ├── character_quotes.html# Quotes by a specific character
│   ├── books.html           # Book list
│   ├── book_detail.html     # Chapter listing for a book
│   ├── quotes.html          # All quotes grouped by movie/character
│   ├── quote_detail.html    # Single quote detail
│   └── random_quote.html    # Random quote page
│
└── static/
    └── css/
        └── style.css        # Dark theme with golden accents & responsive design
```

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.10+** installed
- A free API key from [The One API](https://the-one-api.dev/sign-up)

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/middle-earth-explorer.git
cd middle-earth-explorer
```

### 2. Create & Activate a Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask requests python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
API_KEY=your-one-api-key-here
```

> 🔑 Get your free API key at [the-one-api.dev/sign-up](https://the-one-api.dev/sign-up)

### 5. Run the Application

```bash
python main.py
```

The app will start on `http://127.0.0.1:5000/` by default.

---

## 🌐 API Endpoints

The application consumes the following endpoints from **The One API v2**:

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/v2/book` | List all books |
| `GET` | `/v2/book/{id}/chapter` | Chapters of a specific book |
| `GET` | `/v2/movie` | List all movies |
| `GET` | `/v2/movie/{id}` | Single movie details |
| `GET` | `/v2/movie/{id}/quote` | Quotes from a specific movie |
| `GET` | `/v2/character` | List characters (supports `limit`, `page`, `name`) |
| `GET` | `/v2/character/{id}` | Single character details |
| `GET` | `/v2/character/{id}/quote` | Quotes by a specific character |
| `GET` | `/v2/quote` | List all quotes |
| `GET` | `/v2/quote/{id}` | Single quote detail |
| `GET` | `/v2/quotes/random` | Random quote |

> **Auth:** All endpoints (except `/book`) require `Authorization: Bearer <API_KEY>` header.

---

## 🎨 Design

The app features a **dark theme** inspired by the atmosphere of Middle-earth:

- **Background:** Deep dark tones (`#1a1a1e`)
- **Cards:** Subtle elevated surfaces (`#252530`)
- **Accent:** Golden highlights (`#c9a227`) — reminiscent of the One Ring
- **Typography:** Clean system font stack for readability
- **Interactions:** Smooth hover transitions on cards, links, and buttons
- **Layout:** Responsive CSS Grid adapts from multi-column to single-column on mobile

---

## 🏗️ Architecture Highlights

- **Blueprint-based routing** — Each resource (movies, characters, quotes, books) is a separate Flask Blueprint for clean separation of concerns
- **Centralized API service** — All external HTTP calls go through `services/api_service.py` with a single `_get()` helper, making it easy to manage auth headers and error handling
- **In-memory caching** — Movie and character names are cached in dictionaries to avoid redundant API calls when resolving quote references
- **Environment-based config** — `DevelopmentConfig` and `ProductionConfig` classes for easy environment switching
- **Jinja2 template inheritance** — `base.html` provides the shared layout; all pages extend it with `{% block %}` overrides

---

## ⚠️ Rate Limiting

The One API allows **100 requests per 10 minutes**. If you hit the limit, the app will gracefully return empty results. Wait a few minutes and try again.

---

## 👨‍💻 Developer

<div align="center">
  <a href="https://github.com/WATSONSK14">
    <img src="https://avatars.githubusercontent.com/WATSONSK14" width="120" style="border-radius:50%;" alt="WATSONSK14"/>
  </a>

  ### WATSONSK14

  [![GitHub](https://img.shields.io/badge/GitHub-WATSONSK14-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/WATSONSK14)
  [![Repos](https://img.shields.io/badge/Public_Repos-14-blue?style=for-the-badge&logo=github)](https://github.com/WATSONSK14?tab=repositories)

  <br/>

  **🔧 Tech Stack:** Python · Flask · Tkinter · SQLAlchemy · REST APIs · HTML/CSS

</div>

#### 📌 Other Projects

| Project | Description | Tech |
|---------|-------------|------|
| [☕ Cafe API Site](https://github.com/WATSONSK14/-Cafe-API-Site) | Modern cafe discovery platform with global database, smart filtering & API-key auth | Python, Flask, PostgreSQL |
| [📝 Flask Portfolio Blog](https://github.com/WATSONSK14/Flask-Portfolio-Blog) | Full-stack portfolio with auth, like/dislike system & admin panel | Python, Flask, HTML |
| [📋 TaskFlow Flask](https://github.com/WATSONSK14/TaskFlow-Flask) | Modern task management app with board–list–task hierarchy | Python, Flask, SQLAlchemy |
---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- **[The One API](https://the-one-api.dev/)** — for providing the Lord of the Rings data
- **[J.R.R. Tolkien](https://en.wikipedia.org/wiki/J._R._R._Tolkien)** — for creating Middle-earth
- **[Flask](https://flask.palletsprojects.com/)** — for the wonderful micro-framework

---

<p align="center">
  <i>"Not all those who wander are lost."</i> — J.R.R. Tolkien
</p>
