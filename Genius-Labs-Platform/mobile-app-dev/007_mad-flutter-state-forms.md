# State Management & User Interaction

**Section:** Flutter & Dart

Manage state with setState(), handle text input, and build validated forms in Flutter.

- **Difficulty:** intermediate
- **Estimated time:** 120 min
- **Labs lesson id:** `mad-flutter-state-forms`

---

## Week 3: State Management & User Interaction

By the end of this session, you will know how to manage state using stateful widgets, handle user input, and create and validate forms in Flutter.

## 1. What Is State? (15–20 min)

**State** is any data in your app that can change over time — a counter value, text a user typed, whether a switch is on. When state changes, the UI needs to update to match.

In Flutter, the `setState()` method tells the framework "this data changed — rebuild the UI."

## 2. Build a Counter App (30 min)

A counter app that increases or decreases a number when a button is pressed:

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

**Your turn:** modify the app to add a **reset button** that sets the counter back to zero.

## 3. Handling User Input (20–25 min)

Use `TextField` widgets to accept typed input, and a `TextEditingController` to read the value:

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

**Your turn:** modify the app to **clear the text field** after submission.

## 4. Creating and Validating Forms (30–40 min)

For real forms, use `Form` and `TextFormField` — they add built-in validation. Here is a login form with email and password fields:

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

**Your turn:** create your own form, such as a registration form with name, email, and password fields.

## 5. Wrap-Up & Homework (10–15 min)

**Homework:** build a simple app that collects user input and displays a summary. Include form validation.

### Resources

- **Documentation**: Flutter (https://flutter.dev/docs), Dart (https://dart.dev)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code

**Reflection:** write a brief note on what you found challenging or interesting.

## Knowledge check

1. What does calling setState() do in a StatefulWidget?
   - [ ] It saves data permanently to the device
   - [x] It tells Flutter the state changed so the UI should rebuild
   - [ ] It navigates to a new screen
   - [ ] It validates all form fields
   > setState() notifies Flutter that state has changed, triggering a rebuild of the widget so the UI reflects the new state.

2. Which class do you use to read the text a user typed into a TextField?
   - [ ] TextReader
   - [ ] InputDecoration
   - [x] TextEditingController
   - [ ] FormState
   > A TextEditingController is attached to a TextField and lets you read (and clear) its current text via controller.text.

3. In a Form, what does a validator function return when the input is valid?
   - [ ] true
   - [ ] The valid text
   - [x] null
   - [ ] An empty string
   > Validators return an error message string when input is invalid, and null when the input is valid.

4. Which widget pair is designed for building validated forms?
   - [x] Form and TextFormField
   - [ ] Column and TextField
   - [ ] Scaffold and AppBar
   - [ ] Container and Text
   > Form (with a GlobalKey<FormState>) plus TextFormField widgets provide built-in validation via validate() and onSaved.

