# Dogs vs Cats Image Classification Project

This project implements a Convolutional Neural Network (CNN) to classify images of dogs and cats, based on the Asirra CAPTCHA dataset.

## Project Overview

The project follows a 5-step workflow:

1. **Load Dataset** - Download and extract the dogs vs cats dataset
2. **Visualize Data** - Display sample images to understand the data
3. **Prepare Data** - Organize and preprocess images (resize to 200x200)
4. **Build Model** - Create a VGG16-inspired CNN architecture
5. **Train & Evaluate** - Train with callbacks, optimize, and save the model

## Project Structure

```
Leonards-Image-classifer/
├── src/
│   ├── app.py              # Main application script
│   ├── utils.py            # Utility functions
│   └── explore.ipynb       # Exploration notebook
├── data/
│   ├── raw/                # Raw downloaded dataset
│   ├── interim/            # Temporary intermediate data
│   └── processed/          # Processed data ready for analysis
├── models/                 # Trained model files
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Setup Steps

1. **Clone or navigate to the repository:**
   ```bash
   cd /workspaces/Leonards-Image-classifer
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Project

### Basic Execution

To run the complete pipeline:

```bash
cd src
python app.py
```

This will:
- Download the dataset (if not already present)
- Visualize sample images
- Organize data into train/test splits
- Build the VGG16-inspired model
- Train for up to 20 epochs with early stopping
- Evaluate on test set
- Save the trained model

### Environment Variables

The project uses a `.env` file for configuration (optional for this ML project):

```bash
# .env
DATABASE_URL="postgresql://user:password@localhost:5432/dbname"  # Optional
```

## Model Architecture

The model uses a VGG16-inspired architecture with:

- **5 Convolutional Blocks** - Each with Conv2D layers and MaxPooling
- **Dense Layers** - Flattened features passed through 2 fully connected layers
- **Output** - Softmax activation for binary classification (dog/cat)

```
Input (224, 224, 3)
  ↓
Conv2D (64) + Conv2D (64) → MaxPool
  ↓
Conv2D (128) + Conv2D (128) → MaxPool
  ↓
Conv2D (256) × 3 → MaxPool
  ↓
Conv2D (512) × 3 → MaxPool
  ↓
Conv2D (512) × 3 → MaxPool
  ↓
Flatten
  ↓
Dense (4096) → Dense (4096) → Dense (2)
  ↓
Output: [cat_prob, dog_prob]
```

## Training Details

- **Input Size**: 224×224 pixels (RGB)
- **Batch Size**: 32
- **Epochs**: 20 (with early stopping if validation loss doesn't improve for 5 epochs)
- **Optimizer**: Adam (learning_rate=0.001)
- **Loss**: Categorical Crossentropy
- **Metrics**: Accuracy

### Data Augmentation

For training data:
- Rotation: ±20 degrees
- Width/Height shifts: ±20%
- Shear: 0.2
- Zoom: ±20%
- Horizontal flip: Yes

Test data is only rescaled (1/255) without augmentation.

## Callbacks

### ModelCheckpoint
- Saves the best model based on validation accuracy
- File: `models/best_model.h5`

### EarlyStopping
- Stops training if validation loss doesn't improve for 5 epochs
- Restores weights to best model

## Output Files

After running `app.py`, the following files are created:

```
data/processed/
├── sample_dogs.png          # Visualization of 9 sample dog images
├── sample_cats.png          # Visualization of 9 sample cat images
├── training_history.png     # Accuracy and loss plots
└── organized_data/
    ├── train/
    │   ├── dogs/           # Training dog images (resized to 200×200)
    │   └── cats/           # Training cat images (resized to 200×200)
    └── test/
        ├── dogs/           # Test dog images
        └── cats/           # Test cat images

models/
├── best_model.h5           # Best model checkpoint
└── dog_cat_classifier.h5   # Final saved model
```

## Usage Examples

### After Training

```python
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np

# Load model
model = load_model('models/dog_cat_classifier.h5')

# Predict on a single image
img = load_img('path/to/image.jpg', target_size=(224, 224))
img_array = img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

prediction = model.predict(img_array)
class_names = ['Cat', 'Dog']
predicted_class = class_names[np.argmax(prediction)]
confidence = np.max(prediction)

print(f"Prediction: {predicted_class} ({confidence*100:.2f}%)")
```

## Dataset Information

- **Source**: Microsoft/Petfinder.com (Asirra CAPTCHA dataset)
- **Size**: ~25,000 images
- **Format**: JPG
- **Classes**: Dogs, Cats
- **Train/Test Split**: 80/20
- **Resolution After Processing**: 200×200 pixels

## Expected Performance

- **Target Accuracy**: >95% (challenging dataset, varies with hardware)
- **Training Time**: 1-4 hours depending on hardware (GPU recommended)
- **Model Size**: ~500MB

## Troubleshooting

### Out of Memory
If you encounter memory issues:
1. Reduce batch size in `app.py` (default: 32)
2. Reduce image size (currently: 200×200)
3. Reduce number of epochs

### GPU Usage
To use GPU acceleration:
```bash
# TensorFlow will automatically detect and use GPU if available
# Check GPU availability:
python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"
```

### Dataset Download Issues
If the automatic download fails:
1. Download manually from: https://storage.googleapis.com/datascience-materials/dogs-vs-cats.zip
2. Extract to `data/raw/`
3. Run the script again

## References

- VGG16 Architecture Paper: "Very Deep Convolutional Networks for Large-Scale Image Recognition"
- Original Dataset: https://www.kaggle.com/datasets/shaunbevan/dogs-vs-cats-dataset
- Asirra CAPTCHA: https://www.microsoft.com/en-us/research/publication/asirra-a-captcha-that-exploits-interest-aligned-manual-image-categorization/

## Notes

- The project is designed to be modular and easily extendable
- You can experiment with different architectures by modifying `build_model()`
- Data augmentation parameters can be adjusted in the `main()` function
- For production use, consider:
  - Transfer learning with pre-trained models (VGG16, ResNet50)
  - Additional validation/test splits
  - Model explainability (Grad-CAM, attention maps)
  - Deployment using Flask/FastAPI

## License

This project is part of the 4Geeks Academy Data Science curriculum.
