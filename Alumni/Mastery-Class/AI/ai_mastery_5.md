<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 5: AI Models & Ethics

## Overview:
Introduction to AI Ethics:
Geniuses are introduced to the concept of AI ethics, emphasizing the importance of fairness, transparency, and accountability in AI development and deployment.

1. Dataset Selection:
The MNIST digits dataset is chosen for its simplicity and familiarity, containing images of handwritten digits from 0 to 9.

2. Creation of Biased Dataset:
A biased version of the MNIST dataset is created by selectively removing certain digits (e.g., 7 and 9), simulating real-world scenarios where biased training data may exist.

3. Model Training:
Participants train a machine learning model (e.g., logistic regression) on the biased dataset, highlighting the impact of biased training data on model performance.

4. Model Evaluation:
The trained model is evaluated on a biased testing dataset, demonstrating potential disparities in accuracy and performance due to biased training data.

5. Discussion on AI Ethics:
A facilitated discussion explores the ethical implications of biased AI algorithms, emphasizing the risks of perpetuating societal biases and the importance of fairness and diversity in AI development.

6. Mitigation Strategies:
Participants are introduced to various techniques for mitigating bias in AI algorithms, such as data augmentation, fairness-aware algorithms, and diverse dataset collection.

### Objective:
The activity aims to demonstrate the ethical considerations involved in machine learning, particularly in the context of biased training data and its implications on model performance and societal fairness.

### Material And Prep:
1. Python programming environment (e.g., Jupyter Notebook, Google Colab)
2. Basic understanding of Python programming and machine learning concepts

### Key Terms:
- AI Ethics
- Regression
- Probabilities
- Training Sets
- Biases

## Activity (40 minutes)
***Setup Environment:***
Open a Python environment like Jupyter Notebook or Google Colab.

***Import Libraries:***
In the first cell of the notebook, import necessary libraries:

```code
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
```
1. Load Dataset:
Load the MNIST digits dataset, which contains images of handwritten digits (0-9):

```code
digits = load_digits()
X, y = digits.data, digits.target
```

2. Introduce Bias:
Create a biased version of the dataset by removing certain digits (e.g., 7 and 9):

```code
biased_indices = np.where((y != 7) & (y != 9))[0]
X_biased, y_biased = X[biased_indices], y[biased_indices]
```

3. Split Data:
Split the biased dataset into training and testing sets:

```code
X_train, X_test, y_train, y_test = train_test_split(X_biased, y_biased, test_size=0.2, random_state=42)
```

4. Train Model:
Train a logistic regression model on the biased training data:

```code
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
```

5. Evaluate Model:
Evaluate the model's accuracy on the biased testing data:

```code
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy on biased test data:", accuracy)
```

6. Discuss Ethics:
Lead a discussion on the ethical implications of biased AI algorithms.
Discuss how biased training data can lead to unfair outcomes and reinforce existing societal biases.
Highlight the importance of data diversity, fairness, and transparency in AI development.

7. *Optional:* Mitigate Bias:
Explore techniques to mitigate bias in AI algorithms, such as data augmentation, fairness-aware algorithms, and diverse dataset collection.

8. Conclusion:
Summarize the key learnings from the activity and emphasize the role of developers and researchers in addressing AI ethics issues.



## Key Considerations
- Awareness of the ethical considerations in AI development.
- Understanding of the impact of biased training data on model performance and societal fairness.
- Exploration of mitigation strategies to address bias in AI algorithms.
- Recognition of the importance of fairness, transparency, and accountability in AI development.
