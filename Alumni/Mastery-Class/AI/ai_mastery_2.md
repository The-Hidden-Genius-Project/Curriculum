<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>


# What is machine learning

Machine learning is a part of artificial intelligence that allows computers to learn from data and experiences without being explicitly programmed for every possible situation. It involves algorithms that enable computers to improve their performance on tasks through experience. For example, a machine learning program could learn to recognize patterns, make decisions, or predict outcomes based on the data it is given. Over time, as it receives more data, it adjusts and gets better at its task, much like how a human learns from repeated experiences.

## difference between Machine learning and traditional programming

![alt text](https://github.com/Hgp-GeniusLabs/Curriculum/blob/3e72f5835b8aa756d243cf00538b82c04dcde00e/Alumni/Assets/Ai_Mastery_1.png)

Traditional programming and machine learning are two distinct approaches to creating systems that perform tasks that typically require human intelligence. Both have their unique characteristics and use cases: 

**Traditional Programming:** 

1. *Rule-based:* In traditional programming, developers write specific instructions (rules) for the computer to follow in order to accomplish a task. These rules are encapsulated in functions or algorithms that operate on input data and produce the desired output.
2. *Deterministic:* The behavior of traditional programs is predictable and deterministic; given the same input, it will always produce the same output.
3. *Expertise Required:* Programmers must have a deep understanding of the problem domain to translate the requirements into a set of explicit instructions. This may involve analyzing the problem thoroughly and foreseeing all possible scenarios.
4. *Limited Adaptability:* Traditional programs don't learn from data or adapt to new situations on their own. To modify the behavior of the program, a developer must actively change the code.
5. *Data-independent:* While input data is processed by traditional programs, these programs do not require large datasets to develop. The logic is coded without the need to 'learn' from data.

**Machine Learning:** 
1. *Data-driven:* Machine learning algorithms are built to learn patterns from large datasets rather than following explicit instructions. Developers feed data into algorithms, which then develop their own rules to make predictions or decisions.
2. *Probabilistic:* Machine learning models often produce probabilistic results, meaning that the output is based on the probability of certain conditions or features within the input data.
3. *Auto-adaptation:* Machine learning models have the ability to improve automatically through experience. As they are exposed to more data over time, they can adapt to changes in the underlying data patterns.
4. *Requires Data:* To train a machine learning model, a significant amount of relevant data is usually required. The quality and quantity of the training data have a substantial impact on the model's performance.
5. *Domain Knowledge:* While a deep understanding of the problem domain is beneficial, some machine learning models can discover unexpected relationships within the data that may not be evident to human experts. Machine learning is ideal for situations where the rules are too complex or numerous for humans to codify based on knowledge and intuition alone, like natural language processing, image recognition, or complex decision making with many variables. Traditional programming remains effective for tasks with well-defined rules and clear logic, such as data processing workflows, simple calculations, or user interface behavior.

## Types of Machine Learning
**Video:** [Supervised vs Unsupervised Learning](https://www.youtube.com/watch?v=W01tIRP_Rqs)

Machine learning can be broadly classified into three types based on the kind of data and feedback available to the learning system: 
1. **Supervised Learning:** This type of learning algorithm involves a teacher who provides the machine learning system with labeled input/output pairs. The goal of the system is to learn a general rule that maps inputs to outputs. It's like a student learning with the help of solved examples. - **Example applications:** Spam detection, image recognition, and weather forecasting.
2. **Unsupervised Learning:** Unsupervised learning algorithms operate on input data without labeled responses, thus there is no teacher to guide the system. The goal is to find structure in the input like grouping or clustering of data points. It's like a student trying to understand a concept by identifying patterns in examples without explicit answers. - **Example applications:** Market segmentation, social network analysis, and organizing large photo databases.
3. **Reinforcement Learning:** In reinforcement learning, a software agent takes actions in an environment, and based on the rewards or penalties it receives, it learns to choose actions that maximize the cumulative reward. It's similar to teaching a pet tricks through a system of rewards and deterrents. - **Example applications:** Autonomous vehicles, game playing (like AlphaGo), and robotics.

 There are subcategories and variations within these three types, including: 
 
 - **Semi-supervised Learning:** A hybrid between supervised and unsupervised learning where the system learns from a dataset that includes both labeled and unlabeled data, usually mostly unlabeled.
- **Self-supervised Learning:** A form of unsupervised learning where the data provides the supervision. The algorithm might predict missing words in a sentence, for example.
- **Transfer Learning:** Instead of starting the learning process from scratch, the model is pre-trained on a similar task and fine-tuned for a specific task.
- **Multi-instance Learning:** Instead of receiving a single instance, the algorithm is given a bag of instances and the label applies to the entire bag.
- **Active Learning:** The model can query a user or some other interactive interface to obtain outputs at new data points. These categories help us understand the broad approaches to machine learning problems, but the field is dynamic, and new methods and hybrids are continually being developed.

## Machine learning in Practice

### Lets build our first Machine Learning Model!!!

First, you need to set up a Google Colab notebook: 
1. Go to http://colab.research.google.com/
2. Sign in with your Google account.
3. Click on 'New Notebook' to create a new Colab notebook.

Below is an example Python code for a simple machine learning model using the Iris dataset. This code can be run in a Google Colab notebook cell:

1. Import Necessary Libraries:

```
{
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
}
```

- numpy and pandas are widely used libraries for numerical computing and data manipulation in Python.
- train_test_split is a function from scikit-learn that splits arrays or matrices into random train and test subsets.
- RandomForestClassifier is an ensemble learning method for classification, based on constructing a multitude of decision trees.
- accuracy_score is a function from scikit-learn used to compute the accuracy classification score.

2. Load Dataset:

```
from sklearn.datasets import load_iris
iris = load_iris()
X = iris.data
y = iris.target
```

- The code imports the Iris dataset using load_iris() function from scikit-learn.
- X contains the features (sepal length, sepal width, petal length, petal width).
- y contains the target variable (species: setosa, versicolor, virginica).

3. Split Dataset:

```
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
```

- This line splits the dataset into training and testing sets.
- X_train and y_train contain the training data and labels, while X_test and y_test contain the testing data and labels.
- test_size=0.2 indicates that 20% of the data will be used for testing, and 80% for training.
- random_state=42 ensures reproducibility of the results.

4. Train Classifier:

```
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
```
- A Random Forest Classifier is initialized with 100 decision trees (n_estimators=100) and trained on the training data.

5. Make Predictions:

```
y_pred = clf.predict(X_test)
```

- Predictions are made on the testing data using the trained classifier.

6. Evaluate Model:

```
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
```

- The accuracy of the model is computed by comparing the predicted labels (y_pred) with the actual labels (y_test) using the accuracy_score function.
- The accuracy score is then printed out.

Make sure to install any required libraries or dependencies if they are not already available in the Colab environment by using `!pip install library_name`. 
Google Colab usually comes with common libraries like scikit-learn pre-installed, so you typically won't need to install them manually. However, if for some reason you do need to install scikit-learn, you can do it by running `!pip install scikit-learn` in a Colab cell.
