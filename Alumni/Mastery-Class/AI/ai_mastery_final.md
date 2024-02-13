<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Week 10: GUI & Webframes

## Overview:
1. Setting Up:

Participants will create a new Python file named chatbot.py within Visual Studio Code to serve as the main script for the chatbot application.

2. Creating GUI Components:

Participants will import the Tkinter module and create the main application window along with labels, entry fields, and buttons for user interaction.
They will organize these components to create a user-friendly interface for the chatbot.

3. Implementing Basic Chatbot Functionality:

Participants will define a function to handle user input and generate responses from the chatbot.
They will use simple pattern matching or predefined responses to simulate conversation with the chatbot.

4. Displaying Chatbot Responses:

Participants will integrate the chatbot's responses into the GUI, displaying them in a chat history text widget.
They will ensure that user input and chatbot responses are clearly distinguished within the interface.

5. Interactivity and Testing:

Participants will test the chatbot by interacting with it through the GUI.
They will type messages in the entry field and observe the chatbot's responses displayed in the chat history.

6. Reflection and Enhancement:

Participants will reflect on the process of building the chatbot and its functionality.
They will discuss possible enhancements or additional features that could be added to improve the chatbot's capabilities or user experience.

7. Conclusion:

The activity will conclude with a summary of key learnings and insights gained from building the chatbot application.
Participants will be encouraged to explore further customization and expansion of the chatbot, as well as continue learning about GUI development with Tkinter.

### Objective:
The objective of this activity is to create a simple chatbot application using Tkinter, a GUI toolkit for Python, within Visual Studio Code (VSCode). Geniuses will practice building a graphical user interface (GUI) and implementing basic chatbot functionality.

### Material And Prep:
- Visual Studio Code (VSCode) installed on your system
- Python extension installed in VSCode
- Basic understanding of Python programming concepts

### Key Terms:
- Tkinter
- UI/UX
- Widgets
- Conditionals
- GUI

## Activity (40 minutes)
1. Setup:

Open Visual Studio Code.
Create a new Python file named chatbot.py.

2. Import Tkinter:

- Import the Tkinter module to create the GUI for the chatbot.

```code
import tkinter as tk
```
3. Create GUI Components:

Create the main application window and add components such as labels, entry fields, and buttons for user interaction.

```code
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
```

4. Implement Basic Chatbot Functionality:

Implement basic chatbot functionality to respond to user input.
For simplicity, use predefined responses or a basic pattern matching approach.

 ```code
def respond_to_message(message):
    # Simple pattern matching to respond to greetings
    if "hello" in message.lower():
        return "Hello! How can I help you?"
    elif "how are you" in message.lower():
        return "I'm just a simple chatbot. How can I assist you?"
    else:
        return "I'm sorry, I didn't understand that."
```

5. Display Chatbot Responses:

Display chatbot responses in the chat history text widget.

 ```code
def send_message():
    user_input = user_input_entry.get()
    # Add user input to chat history
    chat_history_text.insert(tk.END, "You: " + user_input + "\n")
    # Get chatbot response
    bot_response = respond_to_message(user_input)
    # Add chatbot response to chat history
    chat_history_text.insert(tk.END, "Chatbot: " + bot_response + "\n")
    user_input_entry.delete(0, tk.END)  # Clear the entry field
```

6. Run the Chatbot:

Run the chatbot application by starting the Tkinter event loop.

```code
root.mainloop()
```

7. Testing and Interaction:

Test the chatbot application by typing messages in the entry field and observing the responses displayed in the chat history.

8. Reflection and Enhancement:

- Reflect on the process of building the chatbot and its functionality.
- Discuss possible enhancements or additional features that could be added to improve the chatbot.

9. Conclusion:

- Summarize key learnings from the activity.
- Encourage Geniuses to explore further customization and expansion of the chatbot application.
## Key Considerations
- Familiarity with building GUI applications in Python using Tkinter within the VSCode environment.
- Understanding of basic chatbot functionality and user interface design principles.
- Proficiency in integrating user input and chatbot responses into a graphical interface for interactive communication.
- Application of problem-solving skills to simulate conversation and implement simple pattern matching algorithms for chatbot responses.

