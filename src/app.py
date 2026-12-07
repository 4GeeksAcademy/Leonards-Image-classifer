import os
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import shutil
from PIL import Image

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPool2D, Flatten, Dense
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping
from tensorflow.keras.optimizers import Adam

from utils import setup_data_structure, get_available_ram, load_dataset_low_ram, load_dataset_high_ram

# Configuration
DATA_DIR = "data/raw"
PROCESSED_DIR = "data/processed"
MODELS_DIR = "models"
IMAGE_SIZE = 200
TRAIN_SIZE = 0.8

def download_dataset():
    """Download and extract the dogs vs cats dataset"""
    print("Downloading dogs vs cats dataset...")
    import urllib.request
    import zipfile
    
    url = "https://storage.googleapis.com/datascience-materials/dogs-vs-cats.zip"
    zip_path = "dogs-vs-cats.zip"
    
    try:
        if not os.path.exists(zip_path):
            print(f"Downloading from {url}...")
            urllib.request.urlretrieve(url, zip_path)
        
        if not os.path.exists(os.path.join(DATA_DIR, "train")):
            print("Extracting dataset...")
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(DATA_DIR)
        
        print("Dataset ready!")
        return True
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        return False

def visualize_sample_images(num_samples=9):
    """Visualize sample images from dogs and cats"""
    print("\nVisualizing sample images...")
    
    train_dir = os.path.join(DATA_DIR, "train")
    if not os.path.exists(train_dir):
        print("Train directory not found. Please download the dataset first.")
        return
    
    dog_files = [f for f in os.listdir(train_dir) if f.startswith("dog")][:num_samples]
    cat_files = [f for f in os.listdir(train_dir) if f.startswith("cat")][:num_samples]
    
    # Visualize dogs
    fig, axes = plt.subplots(3, 3, figsize=(10, 10))
    fig.suptitle("Sample Dog Images", fontsize=16)
    for idx, ax in enumerate(axes.flatten()):
        if idx < len(dog_files):
            img = Image.open(os.path.join(train_dir, dog_files[idx]))
            ax.imshow(img)
            ax.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(PROCESSED_DIR, "sample_dogs.png"))
    plt.close()
    
    # Visualize cats
    fig, axes = plt.subplots(3, 3, figsize=(10, 10))
    fig.suptitle("Sample Cat Images", fontsize=16)
    for idx, ax in enumerate(axes.flatten()):
        if idx < len(cat_files):
            img = Image.open(os.path.join(train_dir, cat_files[idx]))
            ax.imshow(img)
            ax.axis('off')
    plt.tight_layout()
    plt.savefig(os.path.join(PROCESSED_DIR, "sample_cats.png"))
    plt.close()
    
    print("Sample images saved to processed directory")

def organize_data_for_flow():
    """Organize data into train/test subdirectories for ImageDataGenerator.flow_from_directory"""
    print("\nOrganizing data for flow_from_directory...")
    
    train_dir = os.path.join(DATA_DIR, "train")
    flow_dir = os.path.join(PROCESSED_DIR, "organized_data")
    
    if not os.path.exists(train_dir):
        print("Train directory not found.")
        return False
    
    # Create directory structure
    os.makedirs(os.path.join(flow_dir, "train", "dogs"), exist_ok=True)
    os.makedirs(os.path.join(flow_dir, "train", "cats"), exist_ok=True)
    os.makedirs(os.path.join(flow_dir, "test", "dogs"), exist_ok=True)
    os.makedirs(os.path.join(flow_dir, "test", "cats"), exist_ok=True)
    
    dog_files = [f for f in os.listdir(train_dir) if f.startswith("dog")]
    cat_files = [f for f in os.listdir(train_dir) if f.startswith("cat")]
    
    split_idx_dogs = int(len(dog_files) * TRAIN_SIZE)
    split_idx_cats = int(len(cat_files) * TRAIN_SIZE)
    
    # Copy and resize dog images
    for i, f in enumerate(dog_files):
        src = os.path.join(train_dir, f)
        try:
            img = Image.open(src)
            img = img.resize((IMAGE_SIZE, IMAGE_SIZE))
            
            if i < split_idx_dogs:
                dst = os.path.join(flow_dir, "train", "dogs", f)
            else:
                dst = os.path.join(flow_dir, "test", "dogs", f)
            img.save(dst)
        except Exception as e:
            print(f"Error processing {f}: {e}")
    
    # Copy and resize cat images
    for i, f in enumerate(cat_files):
        src = os.path.join(train_dir, f)
        try:
            img = Image.open(src)
            img = img.resize((IMAGE_SIZE, IMAGE_SIZE))
            
            if i < split_idx_cats:
                dst = os.path.join(flow_dir, "train", "cats", f)
            else:
                dst = os.path.join(flow_dir, "test", "cats", f)
            img.save(dst)
        except Exception as e:
            print(f"Error processing {f}: {e}")
    
    print(f"Data organized: {len(dog_files)} dogs, {len(cat_files)} cats")
    return flow_dir

def build_model(input_shape=(224, 224, 3)):
    """Build VGG16-inspired CNN model"""
    print("\nBuilding VGG16-inspired model...")
    
    model = Sequential()
    
    # Block 1
    model.add(Conv2D(input_shape=input_shape, filters=64, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=64, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(MaxPool2D(pool_size=(2, 2), strides=(2, 2)))
    
    # Block 2
    model.add(Conv2D(filters=128, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=128, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(MaxPool2D(pool_size=(2, 2), strides=(2, 2)))
    
    # Block 3
    model.add(Conv2D(filters=256, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=256, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=256, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(MaxPool2D(pool_size=(2, 2), strides=(2, 2)))
    
    # Block 4
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(MaxPool2D(pool_size=(2, 2), strides=(2, 2)))
    
    # Block 5
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(Conv2D(filters=512, kernel_size=(3, 3), padding="same", activation="relu"))
    model.add(MaxPool2D(pool_size=(2, 2), strides=(2, 2)))
    
    # Dense layers
    model.add(Flatten())
    model.add(Dense(units=4096, activation="relu"))
    model.add(Dense(units=4096, activation="relu"))
    model.add(Dense(units=2, activation="softmax"))
    
    print(f"Model created with {len(model.layers)} layers")
    return model

def compile_model(model):
    """Compile the model"""
    optimizer = Adam(learning_rate=0.001)
    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    print("Model compiled")

def train_model(model, train_data, test_data, epochs=20):
    """Train the model with callbacks"""
    print("\nTraining model...")
    
    # Create callbacks
    checkpoint = ModelCheckpoint(
        os.path.join(MODELS_DIR, 'best_model.h5'),
        monitor='val_accuracy',
        save_best_only=True,
        mode='max',
        verbose=1
    )
    
    early_stop = EarlyStopping(
        monitor='val_loss',
        patience=5,
        verbose=1,
        restore_best_weights=True
    )
    
    # Train
    history = model.fit(
        train_data,
        validation_data=test_data,
        epochs=epochs,
        callbacks=[checkpoint, early_stop],
        verbose=1
    )
    
    return history

def evaluate_model(model, test_data):
    """Evaluate model on test set"""
    print("\nEvaluating model...")
    loss, accuracy = model.evaluate(test_data, verbose=0)
    print(f"Test Loss: {loss:.4f}")
    print(f"Test Accuracy: {accuracy:.4f}")
    return loss, accuracy

def save_model(model, model_name="dog_cat_classifier.h5"):
    """Save the trained model"""
    model_path = os.path.join(MODELS_DIR, model_name)
    model.save(model_path)
    print(f"Model saved to {model_path}")

def plot_training_history(history):
    """Plot training and validation metrics"""
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    
    # Accuracy
    axes[0].plot(history.history['accuracy'], label='Train Accuracy')
    axes[0].plot(history.history['val_accuracy'], label='Val Accuracy')
    axes[0].set_title('Model Accuracy')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Accuracy')
    axes[0].legend()
    
    # Loss
    axes[1].plot(history.history['loss'], label='Train Loss')
    axes[1].plot(history.history['val_loss'], label='Val Loss')
    axes[1].set_title('Model Loss')
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Loss')
    axes[1].legend()
    
    plt.tight_layout()
    plt.savefig(os.path.join(PROCESSED_DIR, 'training_history.png'))
    plt.close()
    print("Training history plot saved")

def main():
    """Main execution function"""
    print("=" * 60)
    print("Dogs vs Cats Image Classification Project")
    print("=" * 60)
    
    # Setup
    setup_data_structure([DATA_DIR, PROCESSED_DIR, MODELS_DIR])
    
    # Step 1: Download dataset
    print("\nStep 1: Loading Dataset")
    if not os.path.exists(os.path.join(DATA_DIR, "train")):
        download_dataset()
    
    # Step 2: Visualize data
    print("\nStep 2: Visualizing Sample Images")
    visualize_sample_images()
    
    # Step 3: Organize data for model training
    print("\nStep 3: Preparing Data for Model")
    flow_dir = organize_data_for_flow()
    
    # Create data generators
    print("\nCreating data generators...")
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        shear_range=0.2,
        zoom_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    test_datagen = ImageDataGenerator(rescale=1./255)
    
    train_data = train_datagen.flow_from_directory(
        os.path.join(flow_dir, "train"),
        target_size=(224, 224),
        batch_size=32,
        class_mode='categorical'
    )
    
    test_data = test_datagen.flow_from_directory(
        os.path.join(flow_dir, "test"),
        target_size=(224, 224),
        batch_size=32,
        class_mode='categorical'
    )
    
    # Step 4: Build and train model
    print("\nStep 4: Building and Training Model")
    model = build_model()
    compile_model(model)
    
    history = train_model(model, train_data, test_data, epochs=20)
    
    # Step 5: Evaluate and save
    print("\nStep 5: Evaluating and Saving Model")
    evaluate_model(model, test_data)
    plot_training_history(history)
    save_model(model)
    
    print("\n" + "=" * 60)
    print("Project completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    main()

