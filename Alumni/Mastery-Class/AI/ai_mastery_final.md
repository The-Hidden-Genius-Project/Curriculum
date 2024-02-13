<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 3: Supervised Learning

## Overview:
- Geniuses will gain a deeper knowledge of Machine Learning.
- Geniuses will gain a deeper knowledge of Supervised Learning.
- We will see an implementation of how to work on simple models that required "Supervision".
- Genius will gain understanding on what a 1:1 relationship in AI means.

### Objective:
- Practice Supervised Learning

### Material And Prep:
[Teachable Machine 2](https://teachablemachine.withgoogle.com)

[Jumping Game](https://teachable-arcade.glitch.me/)


### Key Terms:
- Supervised Learning
- Models
- Probabilities
- 1:1 relationship
- Classical Algorithms

## Activity (40 minutes)
1. Setup:

Open Visual Studio Code.
Create a new Python file named chatbot.py.

2. Import Tkinter:

- Import the Tkinter module to create the GUI for the chatbot.

```code
import tkinter as tk
```
Create GUI Components:

Create the main application window and add components such as labels, entry fields, and buttons for user interaction.
Example:

python
Copy code
# Create main application window
root = tk.Tk()
root.title("Simple Chatbot")

# Create label for chat history
chat_history_label = tk.Label(root, text="Chat History:")
chat_history_label.pack()

# Create text widget to display chat history
chat_history_text = tk.Text(root, width=50, height=10)
chat_history_text.pack()

# Create label and entry field for user input
user_input_label = tk.Label(root, text="User Input:")
user_input_label.pack()
user_input_entry = tk.Entry(root, width=50)
user_input_entry.pack()

# Create send button
def send_message():
    user_input = user_input_entry.get()
    # Add user input to chat history
    chat_history_text.insert(tk.END, "You: " + user_input + "\n")
    user_input_entry.delete(0, tk.END)  # Clear the entry field
send_button = tk.Button(root, text="Send", command=send_message)
send_button.pack()
Implement Basic Chatbot Functionality:

Implement basic chatbot functionality to respond to user input.
For simplicity, use predefined responses or a basic pattern matching approach.
Example:

python
Copy code
def respond_to_message(message):
    # Simple pattern matching to respond to greetings
    if "hello" in message.lower():
        return "Hello! How can I help you?"
    elif "how are you" in message.lower():
        return "I'm just a simple chatbot. How can I assist you?"
    else:
        return "I'm sorry, I didn't understand that."
Display Chatbot Responses:

Display chatbot responses in the chat history text widget.
Example:

python
Copy code
def send_message():
    user_input = user_input_entry.get()
    # Add user input to chat history
    chat_history_text.insert(tk.END, "You: " + user_input + "\n")
    # Get chatbot response
    bot_response = respond_to_message(user_input)
    # Add chatbot response to chat history
    chat_history_text.insert(tk.END, "Chatbot: " + bot_response + "\n")
    user_input_entry.delete(0, tk.END)  # Clear the entry field
Run the Chatbot:

Run the chatbot application by starting the Tkinter event loop.
Example:

python
Copy code
root.mainloop()
Testing and Interaction:

Test the chatbot application by typing messages in the entry field and observing the responses displayed in the chat history.
Reflection and Enhancement:

Reflect on the process of building the chatbot and its functionality.
Discuss possible enhancements or additional features that could be added to improve the chatbot.
Conclusion:

Summarize key learnings from the activity.
Encourage participants to explore further customization and expansion of the chatbot application.
## Key Considerations
- Discussion: What theories do we have for why #2 was easier to play, or more fun? How could we test those theories?
- Discussion: What made some games more or less fun to play? What was the highest scoring one? What ideas do you have for how to make it better?

