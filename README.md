# 🌦️ Weatherly

A desktop weather dashboard app built with **Python + PyQt5**, powered by the OpenWeatherMap API.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![PyQt5](https://img.shields.io/badge/PyQt5-GUI-green.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

<!-- Add your demo GIF here once recorded -->
![Demo](screenshots/demo.gif)

## ✨ Features

- 🎬 Animated loading screen with fade transitions
- 🔍 City search with smart autocomplete (Kerala cities + major world cities)
- 📊 Live weather dashboard: temperature, humidity, wind, pressure, visibility
- 🌅 Sunrise & sunset times (timezone-aware)
- 🌡️ Celsius / Fahrenheit toggle
- 🖼️ Dynamic background image based on weather condition (rain, clear, clouds, snow, etc.)
- ⚠️ Graceful error handling (invalid city, no internet, timeout)

## 🛠️ Built With

- **Python 3**
- **PyQt5** — GUI framework
- **Qt Designer** — UI layout (`.ui` → `pyuic5` workflow)
- **OpenWeatherMap API** — live weather data
- **requests** — HTTP calls
- **python-dotenv** — environment variable management

## 📸 Screenshots

| Loading | Search | Dashboard |
|---------|--------|-----------|
| ![alt](screenshots/img.png) | ![alt](screenshots/img2.png) |![alt](screenshots/img3.png) |

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- A free API key from [OpenWeatherMap](https://openweathermap.org/api)

### Installation

```bash
# Clone the repo
git clone https://github.com/Akshay7770000/weatherly.git
cd weatherly

# Install dependencies
pip install -r requirements.txt

# Set up your API key
cp .env.example .env
# then open .env and paste your OpenWeatherMap API key
```

### Run

```bash
python main.py
```

## 📁 Project Structure

```
weatherly/
├── main.py              # App logic & API calls
├── weatherly.py          # Auto-generated UI (from weatherly.ui via pyuic5)
├── resource_rc.py        # Compiled Qt resources — includes all images (from pyrcc5)
├── weatherly.ui           # Qt Designer source file
├── resource.qrc           # Resource file listing image assets (optional, if available)
├── requirements.txt
├── .env.example
└── README.md
```

> **Note:** All images (backgrounds, weather icons, logo) are compiled directly into `resource_rc.py` using Qt's resource system (`pyrcc5`) — no separate `images/` folder is needed to run the app.

## 🧠 What I Learned

Building Weatherly helped me get hands-on with:
- Multi-page UIs using `QStackedWidget`
- Smooth UI transitions with `QPropertyAnimation` and `QGraphicsOpacityEffect`
- Consuming a REST API and mapping JSON responses to UI elements
- Handling real-world edge cases (bad city names, no internet, timeouts)
- Packaging a PyQt5 app cleanly for version control

## 🗺️ Roadmap / Future Improvements

- [ ] Add 5-day forecast view
- [ ] Add geolocation-based "current location" weather
- [ ] Package as a standalone `.exe` with PyInstaller
- [ ] Add unit tests


## 🙋 About Me

Built by Akshay — B.Tech AI & ML student, exploring Python, PyQt5, and AI/ML projects as I build toward internship-readiness.

- GitHub: [https://github.com/Akshay7770000]
- LinkedIn: [https://www.linkedin.com/in/akshaynath-s-4a5002373/]
