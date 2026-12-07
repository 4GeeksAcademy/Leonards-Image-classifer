# Quick Start Guide - Dogs vs Cats Image Classifier

## Overview
This project classifies images of dogs and cats using a Convolutional Neural Network (CNN) inspired by VGG16 architecture.

## 🚀 Getting Started (5 minutes)

### 1. Verify Setup
```bash
cd src
python test_setup.py
```
Expected output: ✓ All tests passed!

### 2. Download Dataset
The dataset will download automatically on first run. If you prefer to download manually:
- Download: https://storage.googleapis.com/datascience-materials/dogs-vs-cats.zip
- Extract to: `data/raw/`

### 3. Run the Project
```bash
cd src
python app.py
```

The script will:
- ✓ Download dataset (if needed)
- ✓ Visualize sample images
- ✓ Organize and resize images to 224×224
- ✓ Build VGG16-inspired CNN model
- ✓ Train for up to 20 epochs with early stopping
- ✓ Save trained model to `models/dog_cat_classifier.h5`

**Expected Runtime:** 1-4 hours (depends on hardware)

## 📊 What Gets Generated

After running, check these files:

```
data/processed/
  ├── sample_dogs.png          # 9 sample dog images
  ├── sample_cats.png          # 9 sample cat images
  ├── training_history.png     # Accuracy & loss charts
  └── organized_data/
      ├── train/              # Training images (dogs & cats folders)
      └── test/               # Test images (dogs & cats folders)

models/
  ├── best_model.h5           # Best checkpoint during training
  └── dog_cat_classifier.h5   # Final model
```

## 🔧 Customization

### Speed Up Training (CPU users)
Edit `src/app.py` and change:
```python
# Reduce batch size
train_data = train_datagen.flow_from_directory(..., batch_size=16)  # was 32

# Reduce epochs
history = train_model(model, train_data, test_data, epochs=5)  # was 20

# Reduce image size (note: may reduce accuracy)
IMAGE_SIZE = 128  # was 200
```

### Use Pre-trained Model
Instead of training from scratch:
```python
# Install transfer learning libraries
pip install tensorflow-hub

# Use pre-trained model in app.py
# (See PROJECT_GUIDE.md for details)
```

## 📈 Expected Results

- **Training Accuracy:** 90-98%
- **Test Accuracy:** 85-95%
- **Model Size:** ~500 MB
- **Training Time:** 1-4 hours (CPU), 15-30 minutes (GPU)

## 🐛 Troubleshooting

### "No module named 'tensorflow'"
```bash
pip install tensorflow keras
```

### "Memory Error"
Reduce batch size or image size in `src/app.py`:
```python
batch_size=16  # reduce from 32
IMAGE_SIZE = 128  # reduce from 200
```

### Dataset Download Fails
Download manually from: https://storage.googleapis.com/datascience-materials/dogs-vs-cats.zip
Extract to `data/raw/`

### GPU Not Being Used
CPU training is slower but works fine. Training on CPU will take 1-4 hours depending on your system.

## 📚 Project Structure
```
Leonards-Image-classifer/
├── src/
│   ├── app.py              # Main script
│   ├── utils.py            # Helper functions
│   ├── test_setup.py       # Verification script
│   └── explore.ipynb       # Exploration notebook
├── data/
│   ├── raw/                # Raw dataset (auto-downloaded)
│   ├── interim/            # Temporary files
│   └── processed/          # Processed data & visualizations
├── models/                 # Trained models
├── requirements.txt        # Dependencies
├── PROJECT_GUIDE.md        # Detailed guide
└── QUICKSTART.md          # This file
```

## 🎯 Next Steps

1. **Understand the Results**
   - Check `data/processed/training_history.png` for accuracy/loss curves
   - Check `data/processed/sample_dogs.png` and `.../sample_cats.png`

2. **Make Predictions**
   ```python
   from tensorflow.keras.models import load_model
   from PIL import Image
   import numpy as np
   
   model = load_model('models/dog_cat_classifier.h5')
   img = Image.open('path/to/image.jpg').resize((224, 224))
   img_array = np.array(img) / 255.0
   img_array = np.expand_dims(img_array, axis=0)
   
   prediction = model.predict(img_array)
   class_name = "Dog" if prediction[0][1] > 0.5 else "Cat"
   confidence = max(prediction[0]) * 100
   print(f"Prediction: {class_name} ({confidence:.1f}%)")
   ```

3. **Improve the Model**
   - Use transfer learning (pretrained ImageNet weights)
   - Add data augmentation
   - Experiment with different architectures
   - Fine-tune hyperparameters

## 📖 More Information
- See [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for detailed documentation
- See [explore.ipynb](src/explore.ipynb) for notebook-based exploration

## ✅ Verification Checklist

- [ ] Python 3.8+ installed
- [ ] `pip install -r requirements.txt` completed
- [ ] `python test_setup.py` passes all tests
- [ ] `data/raw/` directory exists (dataset will auto-download)
- [ ] `models/` and `data/processed/` directories exist
- [ ] Run `python app.py` and wait for completion

## 📞 Need Help?

If you encounter issues:
1. Run `test_setup.py` to diagnose the problem
2. Check the troubleshooting section above
3. Review [PROJECT_GUIDE.md](PROJECT_GUIDE.md) for detailed documentation

Good luck! 🚀
