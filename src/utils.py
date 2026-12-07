from dotenv import load_dotenv
from sqlalchemy import create_engine
import pandas as pd
import os
import psutil
import numpy as np
from PIL import Image

# load the .env file variables
load_dotenv()


def db_connect():
    """Connect to the database"""
    engine = create_engine(os.getenv('DATABASE_URL'))
    engine.connect()
    return engine


def setup_data_structure(directories):
    """Create necessary directories"""
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Directory ready: {directory}")


def get_available_ram():
    """Get available RAM in GB"""
    ram = psutil.virtual_memory().total / (1024 ** 3)
    return ram


def load_dataset_high_ram(train_dir, image_size=200):
    """Load all images into memory (for systems with >12GB RAM)"""
    print("Loading dataset into memory...")
    images = []
    labels = []
    
    for filename in os.listdir(train_dir):
        if filename.startswith('dog'):
            label = 1  # dog
        elif filename.startswith('cat'):
            label = 0  # cat
        else:
            continue
        
        try:
            img = Image.open(os.path.join(train_dir, filename))
            img = img.resize((image_size, image_size))
            images.append(np.array(img) / 255.0)
            labels.append(label)
        except Exception as e:
            print(f"Error loading {filename}: {e}")
    
    return np.array(images), np.array(labels)


def load_dataset_low_ram(train_dir, image_size=200, batch_size=32):
    """Load images progressively using generator (for systems with <=12GB RAM)"""
    from tensorflow.keras.preprocessing.image import ImageDataGenerator
    
    print("Setting up progressive image loading...")
    
    datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    # This would be called with organized data directory
    return datagen

