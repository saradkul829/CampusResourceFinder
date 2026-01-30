# UIUC Campus Resource Finder

A web application helping UIUC students discover campus resources for academic success and wellbeing.

## Problem Statement

UIUC students often struggle to discover campus resources that could support their academic success and wellbeing. Information is scattered across multiple websites, and there's no centralized, searchable platform for quickly finding relevant resources.

This web app solves that problem by providing:
- Centralized resource database
- Category-based browsing
- Powerful search functionality
- Detailed resource information
- Clean, mobile-friendly interface

## Features

- **Search & Filter**: Find resources by keyword or category
- **Detailed Information**: Hours, location, contact info, services offered
- **Category Browsing**: Academic Support, Mental Health, Career Services, etc.
- **Ratings**: Community ratings for each resource
- **Responsive Design**: Works on desktop, tablet, and mobile

## Tech Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript
- **Data Storage**: JSON (easily upgradeable to SQL database)

## Installation & Setup

```bash
# Clone repository
git clone https://github.com/saradkul829/CampusResourceFinder.git
cd CampusResourceFinder

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app/app.py
```

Visit `http://localhost:5000` in your browser.

## Project Structure

```
CampusResourceFinder/
|
├── app/
│   ├── app.py              # Main Flask application
│   └── __init__.py
|
├── static/
│   ├── css/
│   │   └── style.css       # Styling
│   └── js/
│       └── main.js         # Frontend interactions
|
├── templates/
│   ├── base.html           # Base template
│   ├── index.html          # Home page
│   ├── resources.html      # Resource listing
│   └── resource_detail.html
|
├── data/
│   └── resources.json      # Resource database
|
├── requirements.txt
└── README.md
```

## Resources Included

- **Academic Support**: CARE, Writers Workshop
- **Mental Health**: Counseling Center
- **Career Services**: Career Center
- **Study Spaces**: Grainger Engineering Library
- **Health Services**: McKinley Health Center
- **Recreation**: Campus Recreation (ARC)
- **Student Support**: Office of Minority Student Affairs

## Future Enhancements

- [ ] User accounts and saved resources
- [ ] Resource ratings and reviews
- [ ] Admin panel for managing resources
- [ ] Integration with UIUC official APIs
- [ ] Mobile app (React Native)
- [ ] Resource recommendations based on major/interests

## PM Skills Demonstrated

- **Product Thinking**: Identified user pain point and built solution
- **MVP Development**: Built functional product with core features
- **User Experience**: Clean, intuitive interface design
- **Feature Prioritization**: Focused on search and discovery first
- **Technical Understanding**: Full-stack web development

## Author

**Sara Kulkarni**
Data Science Freshman @ UIUC
[GitHub](https://github.com/saradkul829)

## License

MIT License

---

*Not affiliated with UIUC | Built to help students succeed*
