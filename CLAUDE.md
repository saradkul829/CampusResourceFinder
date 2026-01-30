# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

UIUC Campus Resource Finder - A Flask web application that helps UIUC students discover campus resources (tutoring, mental health, career services, study spaces, etc.) through search and category browsing.

## Commands

```bash
# Setup virtual environment and install dependencies
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run the Flask application
python app/app.py

# Access at http://localhost:5000
```

## Architecture

### Data Flow
1. Resources stored in `data/resources.json`
2. Flask app (`app/app.py`) loads and serves resources
3. Jinja2 templates render HTML pages
4. Static CSS/JS provide styling and interactivity

### Key Components

**`app/app.py`** - Main Flask application
- `/` - Home page with category grid and search
- `/resources` - Resource listing with filtering (category, search)
- `/resource/<id>` - Individual resource detail page
- `/api/resources` - JSON API endpoint
- `/api/search` - Search API endpoint

**`data/resources.json`** - Resource database
- Each resource has: id, name, category, description, location, hours, contact, website, services, rating, tags

**`templates/`** - Jinja2 HTML templates
- `base.html` - Base layout with navbar and footer
- `index.html` - Home page with hero, search, categories
- `resources.html` - Resource grid with filters
- `resource_detail.html` - Individual resource page

**`static/css/style.css`** - Styling
- UIUC colors: Navy (#13294B), Orange (#FF5F05)
- Responsive grid layouts
- Card-based resource display

## Development Notes

- Flask runs in debug mode by default
- Resources loaded once at startup (restart to reload JSON changes)
- No database - JSON file for simplicity
- Templates use Jinja2 templating
