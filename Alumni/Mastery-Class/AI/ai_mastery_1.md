<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>


# AI
# Foundations of Machine Learning

AI stands for Artificial Intelligence, a discipline within computer science that focuses on creating systems capable of performing tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, understanding natural language, speech recognition, and visual perception. There are several types of AI, ranging from narrow or weak AI, which is designed to perform a specific task (like virtual assistants, image recognition software, or playing chess), to strong or general AI, which would have the ability to understand, learn, and apply knowledge in a broad range of situations, much like a human being. General AI does not yet exist, and it remains an area of ongoing research and speculation. AI technologies include machine learning (where computers learn from data), deep learning (a subset of machine learning with neural networks), natural language processing (understanding and generating human language), robotics (machines capable of complex actions), and expert systems (programs that solve problems by simulating the judgement and behavior of a human or an organization with expert-level knowledge in a particular domain). AI has significant implications across various sectors, including healthcare, education, finance, autonomous driving, and manufacturing, among others. It is a rapidly growing field with immense potential for further advancements and applications.

### Types of AI

Artificial Intelligence (AI) can be categorized based on capabilities and functionalities. Here's a simplified explanation of the main types: 
1. **Narrow AI or Weak AI** - **Task-specific AI**: This AI is designed to perform a single task or a limited set of tasks. Examples include chatbots, virtual assistants like Siri and Alexa, and recommendation systems on Netflix or Amazon. They're "narrow" because they operate under a limited pre-defined range of functions.
2.  **General AI or Strong AI** - **Human-like AI**: The goal here is to create an AI that can understand, learn, and apply its intelligence broadly, as a human does. It's not limited to a single task and can reason, solve problems, and make judgments under uncertainty. General AI doesn't exist yet and is part of ongoing research.
3. **Artificial Superintelligence (ASI)** - **Beyond human-level AI**: This is a hypothetical type of AI that not only mimics or understands human intelligence but also can surpass it. ASI would be better at everything compared to humans, including creativity, decision-making, and emotional relationships.

**It's a topic of speculation and not currently a reality. Based on functionalities, AI can also be divided into:**

1. **Reactive Machines** - These are the most basic types of AI systems that do not store memories or past experiences for future actions. An example would be IBM's Deep Blue, which beat Garry Kasparov in chess.
2. **Limited Memory** - AI systems with limited memory can use historical data to inform decisions. Most current AI, including self-driving cars and chatbots, fall into this category.
3. **Theory of Mind** - This type of AI will, in theory, be able to understand and interpret human emotions, beliefs, and thoughts, and interact socially like a human. However, this level of AI has not been developed yet.
4. **Self-aware AI** - This is a future concept of AI that would be self-aware and conscious of its existence. It's purely speculative and a subject of science fiction at this point. In daily life, most of the AI we interact with is narrow AI, specialized in performing specific tasks with varying levels of complexity. General AI and beyond are largely theoretical and the subject of ongoing research and development.

## What AI do we use?

In Python, AI (Artificial Intelligence) can be implemented using several libraries and frameworks that are designed to provide algorithms and tools for data analysis, machine learning, neural networks, and more. Here are some of the most popular libraries and frameworks for AI in Python: 
1. TensorFlow - An open-source library for numerical computation and machine learning. TensorFlow offers a comprehensive ecosystem of tools, libraries, and community resources that lets researchers push the state-of-the-art in ML, and developers build and deploy ML-powered applications.
2. Keras - A high-level neural networks API, written in Python and capable of running on top of TensorFlow, CNTK, or Theano. It was developed with a focus on enabling fast experimentation.
3. PyTorch - An open-source machine learning library based on the Torch library, used for applications such as computer vision and natural language processing, primarily developed by Facebook's AI Research lab (FAIR).
4. scikit-learn - A simple and efficient tool for data mining and data analysis. It is built on NumPy, SciPy, and matplotlib and provides a range of supervised and unsupervised learning algorithms.
5. Pandas - A library providing high-performance, easy-to-use data structures, and data analysis tools for Python. While it is not an AI library on its own, it's often used for data manipulation and analysis which is a critical part of AI processes.
6. NumPy - A library for the Python programming language, adding support for large, multi-dimensional arrays and matrices, along with a large collection of high-level mathematical functions to operate on these arrays. It serves as the foundational library for scientific computing in Python, and is used by many AI libraries for its robust array operations.
7. SpaCy - An open-source library for Natural Language Processing (NLP) in Python. It's designed to be fast, efficient, and production-ready.
8. OpenAI Gym - A toolkit for developing and comparing reinforcement learning algorithms. It's an open-source project that provides a diverse range of environments for training agent-based systems. Here's an extremely basic example of using scikit-learn to set up a machine learning model to classify iris species:

```python3 from sklearn import datasets from sklearn.model_selection import train_test_split from sklearn.preprocessing import StandardScaler from sklearn.neighbors import KNeighborsClassifier from sklearn.metrics import accuracy_score # Load iris dataset iris = datasets.load_iris() X = iris.data y = iris.target # Split the dataset into training set and test set X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) # Feature scaling scaler = StandardScaler() scaler.fit(X_train) X_train = scaler.transform(X_train) X_test = scaler.transform(X_test) # Initialize the model knn = KNeighborsClassifier(n_neighbors=3) # Train the model knn.fit(X_train, y_train) # Make predictions predictions = knn.predict(X_test) # Evaluate accuracy print(f'Accuracy: {accuracy_score(y_test, predictions) * 100:.2f}%') ``` 

In this example, we used a simple k-nearest neighbors classifier to classify iris species. We loaded the dataset, split it into training and test sets, scaled the features, trained the model, made predictions, and evaluated its accuracy. These steps are typical in a machine learning workflow.
