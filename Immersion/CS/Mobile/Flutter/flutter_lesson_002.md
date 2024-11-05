Here's a consolidated lesson plan for **Week 3: State Management & User Interaction** with code samples for a single session.

---

## **Week 3: State Management & User Interaction**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to manage state using stateful widgets, handle user input, and create and validate forms in Flutter.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)

---

### **Lesson Plan Outline**

1. **Introduction to State Management** (15-20 minutes)
   - **Warm-Up Discussion**: Review key concepts from Week 2, focusing on the difference between stateless and stateful widgets. Briefly discuss why managing state is important in app development.
   - **Lecture**: Explain the concept of state and how it’s used in Flutter. Introduce the `setState()` method for updating UI elements when state changes.

2. **Building a Simple Counter App** (30 minutes)
   - **Demo**: Walk through building a basic counter app that increases or decreases a number when a button is pressed.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: CounterApp(),
         );
       }
     }

     class CounterApp extends StatefulWidget {
       @override
       _CounterAppState createState() => _CounterAppState();
     }

     class _CounterAppState extends State<CounterApp> {
       int _counter = 0;

       void _incrementCounter() {
         setState(() {
           _counter++;
         });
       }

       void _decrementCounter() {
         setState(() {
           _counter--;
         });
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(
             title: Text('Counter App'),
           ),
           body: Center(
             child: Column(
               mainAxisAlignment: MainAxisAlignment.center,
               children: <Widget>[
                 Text(
                   'You have pressed the button this many times:',
                 ),
                 Text(
                   '$_counter',
                   style: Theme.of(context).textTheme.headline4,
                 ),
               ],
             ),
           ),
           floatingActionButton: Row(
             mainAxisAlignment: MainAxisAlignment.end,
             children: [
               FloatingActionButton(
                 onPressed: _incrementCounter,
                 tooltip: 'Increment',
                 child: Icon(Icons.add),
               ),
               SizedBox(width: 10),
               FloatingActionButton(
                 onPressed: _decrementCounter,
                 tooltip: 'Decrement',
                 child: Icon(Icons.remove),
               ),
             ],
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Have students modify the app to add a reset button that sets the counter back to zero. Provide assistance as needed.

3. **Handling User Input** (20-25 minutes)
   - **Lecture**: Explain how to handle user input using `TextField` widgets. Discuss the use of `TextEditingController` to retrieve input values.
   - **Demo**: Create a simple app where users can enter their name, and it gets displayed on the screen.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: InputApp(),
         );
       }
     }

     class InputApp extends StatefulWidget {
       @override
       _InputAppState createState() => _InputAppState();
     }

     class _InputAppState extends State<InputApp> {
       final TextEditingController _controller = TextEditingController();
       String _displayText = "";

       void _updateText() {
         setState(() {
           _displayText = _controller.text;
         });
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(
             title: Text('Input App'),
           ),
           body: Padding(
             padding: const EdgeInsets.all(16.0),
             child: Column(
               children: [
                 TextField(
                   controller: _controller,
                   decoration: InputDecoration(labelText: 'Enter your name'),
                 ),
                 SizedBox(height: 20),
                 ElevatedButton(
                   onPressed: _updateText,
                   child: Text('Submit'),
                 ),
                 SizedBox(height: 20),
                 Text(
                   _displayText,
                   style: TextStyle(fontSize: 24),
                 ),
               ],
             ),
           ),
         );
       }
     }
     ```
   - **Hands-On Activity**: Students modify the app to clear the text field after submission.

4. **Creating and Validating Forms** (30-40 minutes)
   - **Lecture**: Explain form creation using `Form` and `TextFormField` widgets. Discuss form validation techniques.
   - **Demo**: Build a simple login form with email and password fields, including validation logic.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: FormApp(),
         );
       }
     }

     class FormApp extends StatefulWidget {
       @override
       _FormAppState createState() => _FormAppState();
     }

     class _FormAppState extends State<FormApp> {
       final _formKey = GlobalKey<FormState>();
       String _email = '';
       String _password = '';

       void _submitForm() {
         if (_formKey.currentState!.validate()) {
           _formKey.currentState!.save();
           ScaffoldMessenger.of(context).showSnackBar(
             SnackBar(content: Text('Form Submitted')),
           );
         }
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(
             title: Text('Login Form'),
           ),
           body: Padding(
             padding: const EdgeInsets.all(16.0),
             child: Form(
               key: _formKey,
               child: Column(
                 children: [
                   TextFormField(
                     decoration: InputDecoration(labelText: 'Email'),
                     validator: (value) {
                       if (value == null || !value.contains('@')) {
                         return 'Please enter a valid email';
                       }
                       return null;
                     },
                     onSaved: (value) {
                       _email = value!;
                     },
                   ),
                   TextFormField(
                     decoration: InputDecoration(labelText: 'Password'),
                     obscureText: true,
                     validator: (value) {
                       if (value == null || value.length < 6) {
                         return 'Password must be at least 6 characters';
                       }
                       return null;
                     },
                     onSaved: (value) {
                       _password = value!;
                     },
                   ),
                   SizedBox(height: 20),
                   ElevatedButton(
                     onPressed: _submitForm,
                     child: Text('Login'),
                   ),
                 ],
               ),
             ),
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Students create their own form, such as a registration form with name, email, and password fields.

5. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review state management, handling user input, and form validation.
   - **Q&A Session**: Address any questions or concerns from students.
   - **Homework**: Assign students to build a simple app that collects user input and displays a summary. Encourage them to include form validation.

---

### **Assessment & Reflection**
- **Class Participation**: Ensure students are engaged and actively participating in the coding exercises.
- **Homework Review**: Collect and review the apps created for homework to assess understanding.
- **Reflection**: Ask students to write a brief reflection on what they found challenging or interesting.

### **Resources**
- **Documentation**: Flutter (https://flutter.dev/docs), Dart (https://dart.dev)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code
- **Additional Help**: Provide resources like Flutter tutorials and online forums for additional practice.

---

This lesson plan gives students a comprehensive understanding of state management and user interaction in Flutter, with practical coding examples and exercises.
