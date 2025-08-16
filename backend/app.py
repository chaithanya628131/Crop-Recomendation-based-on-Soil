from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import os
import logging

app = Flask(__name__)
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_model_safely(model_path, model_name):
    """Safely load a model with error handling"""
    try:
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"{model_name} file not found: {model_path}")
        return joblib.load(model_path)
    except Exception as e:
        logger.error(f"Error loading {model_name}: {str(e)}")
        raise

# Load models and label encoders with error handling
try:
    crop_model = load_model_safely('crop_model.pkl', 'Crop model')
    disease_model = load_model_safely('disease_model.pkl', 'Disease model')
    label_encoder_crop = load_model_safely('label_encoder_crop.pkl', 'Crop label encoder')
    label_encoder_disease = load_model_safely('label_encoder_disease.pkl', 'Disease label encoder')
    logger.info("All models loaded successfully")
except Exception as e:
    logger.error(f"Failed to load models: {str(e)}")
    exit(1)

def validate_input(data):
    """Validate input data ranges"""
    validations = {
        'nitrogen': (0, 1000, "Nitrogen"),
        'phosphorus': (0, 1000, "Phosphorus"),
        'potassium': (0, 1000, "Potassium"),
        'temperature': (-10, 50, "Temperature"),
        'humidity': (0, 100, "Humidity"),
        'ph_value': (0, 14, "pH value")
    }
    
    errors = []
    for field, (min_val, max_val, display_name) in validations.items():
        if field not in data:
            errors.append(f"Missing required field: {field}")
            continue
            
        try:
            value = float(data[field])
            if value < min_val or value > max_val:
                errors.append(f"{display_name} must be between {min_val} and {max_val}")
        except (ValueError, TypeError):
            errors.append(f"{display_name} must be a valid number")
    
    return errors

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        # Validate input
        validation_errors = validate_input(data)
        if validation_errors:
            return jsonify({'errors': validation_errors}), 400
        
        # Extract and convert values
        features = [[
            float(data['nitrogen']),
            float(data['phosphorus']),
            float(data['potassium']),
            float(data['temperature']),
            float(data['humidity']),
            float(data['ph_value'])
        ]]

        logger.info(f"Making predictions with features: {features[0]}")
        
        # Make predictions
        crop_prediction_encoded = crop_model.predict(features)[0]
        disease_prediction_encoded = disease_model.predict(features)[0]

        # Decode predictions
        predicted_crop = label_encoder_crop.inverse_transform([crop_prediction_encoded])[0]
        predicted_disease = label_encoder_disease.inverse_transform([disease_prediction_encoded])[0]

        return jsonify({
            'success': True,
            'prediction': {
                'crop': predicted_crop,
                'disease': predicted_disease
            }
        })

    except Exception as e:
        logger.error(f"Prediction error: {str(e)}")
        return jsonify({'error': f'An error occurred during prediction: {str(e)}'}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'models_loaded': True})

if __name__ == '__main__':
    app.run(debug=True)
