#  Dog and Cat Image Classifier

An end-to-end image classification project using Convolutional Neural Networks (CNNs), Transfer Learning, and MobileNetV2 to distinguish between images of cats and dogs.

The project was developed using TensorFlow/Keras in Google Colab and deployed locally using FastAPI and HTML, CSS, and JavaScript.

##  Project Overview

This project explores different deep learning approaches for image classification.

Three approaches were implemented and compared:

1. Custom CNN
2. CNN with Data Augmentation
3. MobileNetV2 Transfer Learning

The best-performing model achieved **97.90% test accuracy**.

## 📊 Model Performance

| Model | Test Accuracy |
|---|---:|
| Baseline CNN | 84.28% |
| CNN + Data Augmentation | 84.52% |
| MobileNetV2 (Transfer Learning) | **97.90%** |
| MobileNetV2 (Fine-tuned) | 97.70% |

MobileNetV2 with frozen pretrained layers achieved the best performance.

### Best Model Evaluation

- Test Accuracy: 97.90%
- Test Loss: 0.0611
- Total Test Images: 5,000
- Correct Predictions: 4,895
- Incorrect Predictions: 105

### Confusion Matrix

| Actual / Predicted | Cat | Dog |
|---|---:|---:|
| Cat | 2444 | 56 |
| Dog | 49 | 2451 |

Both classes achieved approximately 98% precision, recall, and F1-score.

## 🧠 Technologies Used

- Python
- TensorFlow and Keras
- MobileNetV2
- NumPy
- Matplotlib
- Scikit-learn
- FastAPI
- HTML
- CSS
- JavaScript
- Google Colab
- Git and GitHub

## 🏗️ Project Architecture

```text
dog-cat-classifier/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── model/
│       └── best_dog_cat_classifier.keras
│
├── frontend/
│   └── index.html
│
├── README.md
└── .gitignore
```

## ⚙️ How It Works

1. A user uploads an image through the web interface.
2. JavaScript sends the image to the FastAPI backend.
3. FastAPI receives and preprocesses the image.
4. The trained MobileNetV2 model predicts the class.
5. The backend returns the predicted class and confidence.
6. The frontend displays the result.

## 💻 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd dog-cat-classifier
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Download or place the trained model

Place `best_dog_cat_classifier.keras` inside:

```text
backend/model/
```

### 5. Run the backend

Open a terminal inside the `backend` directory:

```bash
python -m uvicorn app:app --reload
```

Backend address:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 6. Run the frontend

Open `frontend/index.html` in your browser, or use the VS Code Live Server extension.

## 🔬 Experiments and Learning Outcomes

During this project, I explored:

- Building a CNN architecture from scratch.
- Understanding convolution and max pooling.
- Investigating overfitting.
- Applying data augmentation.
- Understanding transfer learning.
- Using pretrained MobileNetV2.
- Fine-tuning pretrained neural network layers.
- Evaluating models using accuracy, precision, recall, F1-score, and confusion matrices.
- Deploying a trained model through a FastAPI backend.
- Connecting a frontend to a machine learning API.

An important observation was that data augmentation provided only a small improvement in the custom CNN, while transfer learning significantly improved classification performance.

Fine-tuning did not improve the frozen MobileNetV2 model in this experiment.

## 📌 Limitations

- The model is trained specifically to distinguish cats and dogs.
- Predictions on unrelated objects may be unreliable.
- Confidence scores are model outputs, not guarantees of correctness.
- Performance may vary on images that differ significantly from the training dataset.

The test dataset was used during model comparison and experimentation, so the reported results should be considered experimental rather than a final independent benchmark.

## 🔮 Future Improvements

- Improve model generalization.
- Experiment with other pretrained architectures.
- Add prediction history.
- Improve the user interface.
- Deploy the application online.
- Explore real-time image classification.

## 👨‍💻 Author

**Manish Banjara**

First-year BSc Physics and Mathematics student interested in Machine Learning, Artificial Intelligence, Mathematics, and Computational Research.

---

*Built as a hands-on learning project to explore deep learning and practical machine learning deployment.*