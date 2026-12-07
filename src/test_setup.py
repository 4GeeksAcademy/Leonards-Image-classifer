"""
Test script to verify that all dependencies and setup are correct
"""

import sys
import os

def test_imports():
    """Test that all required packages can be imported"""
    print("Testing imports...")
    
    packages = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'matplotlib': 'Matplotlib',
        'PIL': 'Pillow',
        'tensorflow': 'TensorFlow',
        'keras': 'Keras',
        'sklearn': 'Scikit-Learn',
        'psutil': 'psutil',
    }
    
    failed = []
    for module_name, display_name in packages.items():
        try:
            __import__(module_name)
            print(f"  ✓ {display_name}")
        except ImportError as e:
            print(f"  ✗ {display_name}: {e}")
            failed.append(display_name)
    
    # OpenCV is optional, used by keras internally but not by our app
    try:
        import cv2
        print(f"  ✓ OpenCV (optional)")
    except ImportError:
        print(f"  ℹ OpenCV (optional - will use Pillow instead)")
    
    return len(failed) == 0, failed


def test_directories():
    """Test that required directories exist"""
    print("\nTesting directories...")
    
    directories = [
        '../data/raw',
        '../data/interim',
        '../data/processed',
        '../models'
    ]
    
    all_exist = True
    for dir_path in directories:
        abs_path = os.path.abspath(dir_path)
        exists = os.path.exists(abs_path)
        status = "✓" if exists else "✗"
        print(f"  {status} {dir_path}")
        if not exists:
            all_exist = False
            try:
                os.makedirs(abs_path, exist_ok=True)
                print(f"    → Created {dir_path}")
            except Exception as e:
                print(f"    → Failed to create: {e}")
    
    return all_exist


def test_tensorflow_gpu():
    """Test if TensorFlow can access GPU"""
    print("\nTesting TensorFlow configuration...")
    
    try:
        import tensorflow as tf
        gpus = tf.config.list_physical_devices('GPU')
        if gpus:
            print(f"  ✓ GPU detected: {len(gpus)} GPU(s)")
            for gpu in gpus:
                print(f"    - {gpu}")
        else:
            print("  ℹ No GPU detected - will use CPU (slower but functional)")
        
        print(f"  ✓ TensorFlow version: {tf.__version__}")
        return True
    except Exception as e:
        print(f"  ✗ Error testing TensorFlow: {e}")
        return False


def test_model_creation():
    """Test if we can create a simple model"""
    print("\nTesting model creation...")
    
    try:
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import Conv2D, Dense
        
        model = Sequential([
            Conv2D(32, (3, 3), activation='relu', input_shape=(224, 224, 3)),
            Dense(10, activation='softmax')
        ])
        
        print(f"  ✓ Model created successfully")
        print(f"    - Total layers: {len(model.layers)}")
        print(f"    - Total parameters: {model.count_params():,}")
        return True
    except Exception as e:
        print(f"  ✗ Error creating model: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("Dogs vs Cats Classifier - Setup Test")
    print("=" * 60)
    
    # Change to src directory for relative paths
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    results = {
        'Imports': test_imports()[0],
        'Directories': test_directories(),
        'TensorFlow': test_tensorflow_gpu(),
        'Model Creation': test_model_creation(),
    }
    
    print("\n" + "=" * 60)
    print("Summary:")
    print("=" * 60)
    
    all_passed = all(results.values())
    for test_name, passed in results.items():
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"  {status}: {test_name}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n✓ All tests passed! You can run: python app.py")
        return 0
    else:
        print("\n✗ Some tests failed. Please fix the issues above.")
        print("Install missing packages with: pip install -r requirements.txt")
        return 1


if __name__ == "__main__":
    sys.exit(main())

