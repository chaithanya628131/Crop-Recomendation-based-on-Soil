# SmaCro - Smart Crop Recommendation & Disease Detection System

An intelligent agricultural decision support system that recommends optimal crops based on soil metrics and detects plant diseases using machine learning.

## 🌾 Project Overview

**SmaCro** is a comprehensive agricultural tool that combines crop recommendation and disease detection capabilities to help farmers make data-driven decisions. The system analyzes soil parameters (Nitrogen, Phosphorus, Potassium, pH, temperature, humidity) to suggest the most suitable crops and provides disease predictions for better crop management.

## 🚀 Features

### Crop Recommendation
- **Soil-based recommendations**: Analyzes NPK values, pH, temperature, and humidity
- **ML-powered predictions**: Uses trained models for accurate crop suggestions
- **Real-time results**: Instant predictions with confidence scores

### Disease Detection
- **Predictive disease analysis**: Identifies potential diseases based on soil conditions
- **Comprehensive disease database**: Covers common crop diseases
- **Treatment guidance**: Provides actionable advice for disease management

### User Interface
- **Responsive design**: Works on desktop and mobile devices
- **Interactive animations**: Smooth user experience with CSS animations
- **Real-time feedback**: Instant results and recommendations

## 🛠️ Tech Stack

### Frontend
- **HTML5** - Structure and semantic markup
- **CSS3** - Styling and animations
- **JavaScript** - Interactive functionality and API integration
- **Responsive design** - Mobile-first approach

### Backend
- **Python Flask** - RESTful API framework
- **Machine Learning Models** - Crop prediction and disease detection
- **Pickle** - Model serialization
- **JSON** - Data exchange format

## 🚀 Getting Started

### Prerequisites
- Python 3.7+
- Flask
- Required Python packages (see requirements.txt)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/crop-recommendation-system.git
   cd crop-recommendation-system
   ```

2. **Install backend dependencies**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

3. **Start the backend server**
   ```bash
   python app.py
   ```

4. **Open the frontend**
   - Open `frontend/index.html` in your web browser
   - Or serve it using a local server:
   ```bash
   cd frontend
   python -m http.server 8000
   ```

### API Endpoints

- **POST /predict** - Predict crop and potential diseases based on soil data
  ```json
  {
    "nitrogen": 90,
    "phosphorus": 42,
    "potassium": 43,
    "temperature": 20.87,
    "humidity": 82.00,
    "ph_value": 6.50
  }
  ```

## 📊 Data Requirements

The system requires the following soil parameters:
- **Nitrogen (N)** - Range: 0-150
- **Phosphorus (P)** - Range: 0-150
- **Potassium (K)** - Range: 0-200
- **Temperature** - Range: 10-45°C
- **Humidity** - Range: 20-100%
- **pH Value** - Range: 3.5-9.5

### Model Training
To retrain the models:
```bash
cd backend
python train_model.py
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Agricultural datasets from various research institutions
- Open-source machine learning libraries
- Farming communities for feedback and testing

