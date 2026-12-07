"""
Prediction script for Dogs vs Cats Classifier
Shows how to load and use the trained model for predictions
"""

import os
import numpy as np
from pathlib import Path

try:
    from tensorflow.keras.models import load_model
    from PIL import Image
except ImportError:
    print("Error: TensorFlow and Pillow are required. Run: pip install tensorflow pillow")
    exit(1)


class DogCatClassifier:
    """Utility class for loading and using the trained model"""
    
    def __init__(self, model_path="models/dog_cat_classifier.h5"):
        """Initialize the classifier with a trained model"""
        self.model_path = model_path
        self.model = None
        self.class_names = ["Cat", "Dog"]
        self.target_size = (224, 224)
        
        if not os.path.exists(model_path):
            raise FileNotFoundError(
                f"Model not found at {model_path}. "
                f"Please run app.py first to train the model."
            )
        
        print(f"Loading model from {model_path}...")
        self.model = load_model(model_path)
        print("✓ Model loaded successfully")
    
    def predict_image(self, image_path, verbose=True):
        """
        Predict the class of a single image
        
        Args:
            image_path: Path to the image file
            verbose: Whether to print detailed information
            
        Returns:
            dict with keys: 'class', 'confidence', 'probabilities'
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        try:
            # Load and preprocess image
            image = Image.open(image_path).convert('RGB')
            image = image.resize(self.target_size)
            
            # Normalize to 0-1
            image_array = np.array(image) / 255.0
            
            # Add batch dimension
            image_array = np.expand_dims(image_array, axis=0)
            
            # Make prediction
            prediction = self.model.predict(image_array, verbose=0)
            
            # Get class and confidence
            class_idx = np.argmax(prediction[0])
            class_name = self.class_names[class_idx]
            confidence = float(prediction[0][class_idx])
            
            result = {
                'class': class_name,
                'confidence': confidence,
                'probabilities': {
                    'cat': float(prediction[0][0]),
                    'dog': float(prediction[0][1])
                },
                'image_path': image_path
            }
            
            if verbose:
                self._print_result(result)
            
            return result
            
        except Exception as e:
            print(f"Error processing image: {e}")
            return None
    
    def predict_batch(self, image_paths, verbose=True):
        """
        Predict classes for multiple images
        
        Args:
            image_paths: List of paths to image files
            verbose: Whether to print results
            
        Returns:
            List of prediction dictionaries
        """
        results = []
        for image_path in image_paths:
            result = self.predict_image(image_path, verbose=verbose)
            if result:
                results.append(result)
        
        return results
    
    @staticmethod
    def _print_result(result):
        """Pretty print prediction results"""
        print("-" * 50)
        print(f"Image: {result['image_path']}")
        print(f"Prediction: {result['class']}")
        print(f"Confidence: {result['confidence']*100:.2f}%")
        print(f"  Cat: {result['probabilities']['cat']*100:.2f}%")
        print(f"  Dog: {result['probabilities']['dog']*100:.2f}%")
        print("-" * 50)
    
    def get_model_info(self):
        """Print model architecture information"""
        if self.model is None:
            print("No model loaded")
            return
        
        print("\n" + "="*50)
        print("Model Information")
        print("="*50)
        self.model.summary()
        print(f"\nTotal Parameters: {self.model.count_params():,}")
        print(f"Input Shape: {self.model.input_shape}")
        print(f"Output Shape: {self.model.output_shape}")
        print(f"Classes: {', '.join(self.class_names)}")
        print("="*50 + "\n")


def main():
    """Main function demonstrating the classifier"""
    print("\n" + "="*60)
    print("Dogs vs Cats Classifier - Prediction Demo")
    print("="*60 + "\n")
    
    # Initialize classifier
    try:
        classifier = DogCatClassifier()
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
        return 1
    
    # Show model info
    classifier.get_model_info()
    
    # Example: Predict on processed test images if they exist
    test_dir = Path("data/processed/organized_data/test")
    if test_dir.exists():
        print("Sample predictions on test images:\n")
        
        # Find first few images from each class
        dog_dir = test_dir / "dogs"
        cat_dir = test_dir / "cats"
        
        samples = []
        
        # Get 2 dog samples
        if dog_dir.exists():
            dog_samples = list(dog_dir.glob("*.jpg"))[:2]
            samples.extend(dog_samples)
        
        # Get 2 cat samples
        if cat_dir.exists():
            cat_samples = list(cat_dir.glob("*.jpg"))[:2]
            samples.extend(cat_samples)
        
        if samples:
            classifier.predict_batch([str(s) for s in samples])
        else:
            print("No test images found in organized_data/")
    else:
        print("Test images not found. Run app.py first to generate them.")
        print("\nTo make predictions on custom images, use:")
        print("  classifier = DogCatClassifier()")
        print("  result = classifier.predict_image('path/to/image.jpg')")
    
    print("\n" + "="*60)
    print("Usage Examples")
    print("="*60)
    print("""
# Single prediction
from prediction import DogCatClassifier

classifier = DogCatClassifier()
result = classifier.predict_image('path/to/dog.jpg')
print(f"This is a {result['class']} with {result['confidence']*100:.1f}% confidence")

# Batch predictions
results = classifier.predict_batch(['dog1.jpg', 'cat1.jpg', 'dog2.jpg'])
for result in results:
    print(f"{result['image_path']}: {result['class']}")

# Get model info
classifier.get_model_info()
    """)
    print("="*60 + "\n")
    
    return 0


if __name__ == "__main__":
    exit(main())
