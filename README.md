# Data Science Project Boilerplate - Dogs vs Cats Classifier

This project is a **complete implementation of an image classification system** using Convolutional Neural Networks (CNN) to classify images of dogs and cats, based on the Asirra CAPTCHA dataset from Microsoft and Petfinder.com.

## 🎯 Project Overview

**Problem:** Build a CNN model to automatically classify images as either dogs or cats.

**Solution:** Implement a VGG16-inspired deep CNN architecture trained on 25,000+ labeled images.

**Expected Accuracy:** 90-98% (varies with hardware)

## 🚀 Quick Start (5 minutes)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Verify setup
cd src
python test_setup.py

# 3. Run the project
python app.py
```

That's it! The script will:
- ✅ Automatically download the dataset (25,000 dog and cat images)
- ✅ Visualize sample images
- ✅ Preprocess and organize data for training
- ✅ Build and train the VGG16-inspired CNN model
- ✅ Save the trained model and training visualizations

**Full documentation:** See [QUICKSTART.md](QUICKSTART.md) for setup or [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for details.

## 📁 Project Structure

```
Leonards-Image-classifer/
├── src/
│   ├── app.py              # Main application - run this!
│   ├── utils.py            # Helper functions for data loading
│   ├── test_setup.py       # Environment verification script
│   ├── prediction.py       # Load model and make predictions
│   └── explore.ipynb       # Jupyter notebook for exploration
├── data/
│   ├── raw/                # Raw dataset (auto-downloaded on first run)
│   ├── interim/            # Temporary intermediate files
│   └── processed/          # Processed data, visualizations, organized images
├── models/                 # Trained model files
├── requirements.txt        # Python dependencies
├── QUICKSTART.md          # 5-minute quick start guide
├── PROJECT_GUIDE.md       # Detailed documentation
└── README.md              # This file
```

## 🔧 Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- ~5GB disk space (for dataset and model)

### Setup Steps

1. **Clone the repository**
   ```bash
   cd /workspaces/Leonards-Image-classifer
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   cd src
   python test_setup.py
   ```

4. **Run the project**
   ```bash
   python app.py
   ```

## 📊 What You Get

After running `app.py`, the following files are generated:

```
data/processed/
├── sample_dogs.png              # Visualization of 9 sample dog images
├── sample_cats.png              # Visualization of 9 sample cat images
├── training_history.png         # Accuracy and loss curves
└── organized_data/
    ├── train/
    │   ├── dogs/               # 20,000 training dog images (224×224)
    │   └── cats/               # 20,000 training cat images (224×224)
    └── test/
        ├── dogs/               # 5,000 test dog images (224×224)
        └── cats/               # 5,000 test cat images (224×224)

models/
├── best_model.h5               # Best model checkpoint (highest val accuracy)
└── dog_cat_classifier.h5       # Final trained model (~500MB)
```

## 🤖 Model Architecture

**VGG16-Inspired CNN:**
- 5 convolutional blocks (64→128→256→512→512 filters)
- Each block: 2-3 Conv2D layers + MaxPooling
- 2 fully connected dense layers (4096 units each)
- Output: 2-class softmax (Cat/Dog)
- **Total Parameters:** ~138 million

```
Input (224×224×3)
  ↓
Block 1: Conv(64)×2 → MaxPool → 112×112×64
Block 2: Conv(128)×2 → MaxPool → 56×56×128
Block 3: Conv(256)×3 → MaxPool → 28×28×256
Block 4: Conv(512)×3 → MaxPool → 14×14×512
Block 5: Conv(512)×3 → MaxPool → 7×7×512
  ↓
Flatten → 25,088 units
  ↓
Dense(4096) → ReLU
Dense(4096) → ReLU
Dense(2) → Softmax
  ↓
Output: [P(Cat), P(Dog)]
```

## 🎓 Training Configuration

| Parameter | Value |
|-----------|-------|
| Input Size | 224×224 pixels (RGB) |
| Batch Size | 32 |
| Epochs | 20 (with early stopping) |
| Optimizer | Adam (lr=0.001) |
| Loss | Categorical Crossentropy |
| Metrics | Accuracy |
| Train/Test Split | 80/20 |

**Data Augmentation (Training only):**
- Rotation: ±20°
- Width/Height shifts: ±20%
- Shear: 0.2
- Zoom: ±20%
- Horizontal flip: Yes

**Callbacks:**
- **ModelCheckpoint**: Saves best model (highest validation accuracy)
- **EarlyStopping**: Stops if validation loss doesn't improve for 5 epochs

## 📈 Expected Results

- **Training Accuracy:** 92-98%
- **Validation Accuracy:** 88-96%
- **Test Accuracy:** 85-95%
- **Training Time:** 
  - CPU: 1-4 hours
  - GPU: 15-30 minutes

## 🔮 Usage Example

After training, make predictions on new images:

```python
from src.prediction import DogCatClassifier
from PIL import Image

# Load trained model
classifier = DogCatClassifier('models/dog_cat_classifier.h5')

# Single prediction
result = classifier.predict_image('path/to/image.jpg')
print(f"Prediction: {result['class']} ({result['confidence']*100:.1f}%)")

# Batch predictions
results = classifier.predict_batch(['dog1.jpg', 'cat1.jpg', 'dog2.jpg'])

# Get model info
classifier.get_model_info()
```

Or run the prediction script directly:

```bash
cd src
python prediction.py
```

## 🛠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| "No module named tensorflow" | `pip install tensorflow keras` |
| Memory error during training | Reduce batch size (default: 32) or image size (default: 200) |
| Dataset won't download | Download manually from https://storage.googleapis.com/datascience-materials/dogs-vs-cats.zip and extract to `data/raw/` |
| GPU not detected | CPU training is slower but works fine. Training typically takes 1-4 hours. |
| Test setup fails | Run `pip install -r requirements.txt` again, then `python test_setup.py` |

## 📚 Learning Resources

- **CNN Basics:** https://www.deeplearningbook.org/
- **VGG16 Paper:** "Very Deep Convolutional Networks for Large-Scale Image Recognition"
- **Asirra CAPTCHA:** https://www.microsoft.com/en-us/research/publication/asirra-a-captcha-that-exploits-interest-aligned-manual-image-categorization/
- **TensorFlow/Keras:** https://www.tensorflow.org/guide

## 🔄 Workflow

The complete workflow implemented in `app.py`:

1. **Download & Extract** - Get 25,000+ dog/cat images
2. **Visualize** - Display sample images to understand data
3. **Preprocess** - Resize to 224×224, normalize, organize train/test splits
4. **Build Model** - Create VGG16-inspired CNN architecture
5. **Train** - Train with data augmentation and callbacks
6. **Evaluate** - Test on held-out test set
7. **Visualize Results** - Plot training history (accuracy & loss)
8. **Save Model** - Export trained model for inference

## 🚀 Next Steps

After completing the basic project:

### Improvements
- Use **transfer learning** with pretrained ImageNet weights
- Experiment with **data augmentation** strategies
- Try different **architectures** (ResNet, EfficientNet, MobileNet)
- Implement **learning rate scheduling**
- Add **model explainability** (Grad-CAM, attention maps)

### Production Deployment
- Create a **web API** with Flask/FastAPI
- Build a **web interface** for uploads
- Deploy to **cloud** (AWS, GCP, Azure)
- Create **REST endpoints** for predictions
- Add **authentication** and rate limiting

### Advanced Topics
- Multi-task learning (predict breed + species)
- Few-shot learning (learn from limited examples)
- Ensemble methods (combine multiple models)
- Adversarial robustness testing

## 📝 Notes

- The dataset is from Microsoft/Petfinder.com and is used for research purposes
- Original "Asirra" CAPTCHA achieved 80% accuracy with SVM in 2007
- Modern deep learning can achieve >95% accuracy on this task
- Project is designed to be **educational and modular**
- Code is well-commented for understanding

## 📞 Support

If you encounter issues:

1. Check [QUICKSTART.md](QUICKSTART.md) for 5-minute setup
2. Run `python test_setup.py` to diagnose environment issues
3. Review [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for detailed documentation
4. Check the **Troubleshooting** section above
5. Review code comments in `src/app.py`

## 👥 Contributors

This template was built as part of the [Data Science and Machine Learning Bootcamp](https://4geeksacademy.com/us/coding-bootcamps/datascience-machine-learning) by 4Geeks Academy by [Alejandro Sanchez](https://twitter.com/alesanchezr) and many other contributors.

The Dogs vs Cats classification implementation was created as a comprehensive learning project demonstrating:
- CNN architecture design
- Data preprocessing and augmentation
- Model training with callbacks
- Performance evaluation
- Model deployment and inference

## 📄 License

This project is part of the 4Geeks Academy Data Science curriculum.

---

**Ready to get started?** Run `pip install -r requirements.txt && cd src && python test_setup.py && python app.py` 🚀
