# Local Storage & Persistence

**Section:** Flutter & Dart

Persist data across sessions with SharedPreferences for key-value data and SQLite for structured data.

- **Difficulty:** intermediate
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-flutter-local-storage`

---

## Week 7: Local Storage & Persistence

By the end of this session, you will know how to use `SharedPreferences` and `SQLite` to implement local storage in Flutter, and you will build a basic app that persists data across sessions.

## 1. Why Local Storage? (10–15 min)

Think of apps that remember things — your dark mode preference, saved notes, a to-do list. Without local storage, everything resets when the app closes.

Flutter gives you two main options:

- **SharedPreferences** — simple **key-value** storage. Great for settings and small pieces of data.
- **SQLite** (via the `sqflite` plugin) — a real **database** for more complex, structured data like notes or task lists.

Choose based on the shape of your data: a single toggle belongs in SharedPreferences; a growing list of records belongs in SQLite.

## 2. SharedPreferences for Key-Value Storage (25–30 min)

Save and retrieve simple data like user settings:

```dart
import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() => runApp(MyApp());

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: SharedPreferencesExample(),
    );
  }
}

class SharedPreferencesExample extends StatefulWidget {
  @override
  _SharedPreferencesExampleState createState() => _SharedPreferencesExampleState();
}

class _SharedPreferencesExampleState extends State<SharedPreferencesExample> {
  TextEditingController _controller = TextEditingController();
  String _savedText = '';

  @override
  void initState() {
    super.initState();
    _loadSavedText();
  }

  Future<void> _loadSavedText() async {
    SharedPreferences prefs = await SharedPreferences.getInstance();
    setState(() {
      _savedText = prefs.getString('text') ?? '';
    });
  }

  Future<void> _saveText() async {
    SharedPreferences prefs = await SharedPreferences.getInstance();
    prefs.setString('text', _controller.text);
    setState(() {
      _savedText = _controller.text;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('SharedPreferences Example')),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          children: [
            TextField(
              controller: _controller,
              decoration: InputDecoration(labelText: 'Enter text to save'),
            ),
            SizedBox(height: 20),
            ElevatedButton(
              onPressed: _saveText,
              child: Text('Save Text'),
            ),
            SizedBox(height: 20),
            Text('Saved Text: $_savedText'),
          ],
        ),
      ),
    );
  }
}
```

**Your turn:** modify the code to save additional user preferences, such as a dark mode setting.

## 3. SQLite for Structured Data (35–40 min)

For more complex data — like saving notes or a list of tasks — use `sqflite`, a popular SQLite plugin for Flutter. Here is a simple notes app with create and read operations:

```dart
import 'package:flutter/material.dart';
import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart';

void main() => runApp(MyApp());

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: NotesApp(),
    );
  }
}

class NotesApp extends StatefulWidget {
  @override
  _NotesAppState createState() => _NotesAppState();
}

class _NotesAppState extends State<NotesApp> {
  late Database _database;
  List<Map<String, dynamic>> _notes = [];
  TextEditingController _controller = TextEditingController();

  @override
  void initState() {
    super.initState();
    _initDatabase();
  }

  Future<void> _initDatabase() async {
    _database = await openDatabase(
      join(await getDatabasesPath(), 'notes.db'),
      onCreate: (db, version) {
        return db.execute(
          'CREATE TABLE notes(id INTEGER PRIMARY KEY, content TEXT)',
        );
      },
      version: 1,
    );
    _loadNotes();
  }

  Future<void> _loadNotes() async {
    final List<Map<String, dynamic>> notes = await _database.query('notes');
    setState(() {
      _notes = notes;
    });
  }

  Future<void> _addNote() async {
    await _database.insert(
      'notes',
      {'content': _controller.text},
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
    _controller.clear();
    _loadNotes();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text('Notes App')),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          children: [
            TextField(
              controller: _controller,
              decoration: InputDecoration(labelText: 'Enter a note'),
            ),
            SizedBox(height: 20),
            ElevatedButton(
              onPressed: _addNote,
              child: Text('Add Note'),
            ),
            Expanded(
              child: ListView.builder(
                itemCount: _notes.length,
                itemBuilder: (context, index) {
                  return ListTile(
                    title: Text(_notes[index]['content']),
                  );
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}
```

**Your turn:** extend the notes app with features like deleting notes or updating existing ones — that completes the full CRUD (create, read, update, delete) set.

## 4. Wrap-Up & Homework (10–15 min)

**Homework:** build a basic app using `SharedPreferences` or `SQLite` — for example, a task management app where you can add, update, and delete tasks. Explore extra features like sorting or filtering data.

### Resources

- **Documentation**:
  - SharedPreferences (https://pub.dev/packages/shared_preferences)
  - sqflite (https://pub.dev/packages/sqflite)
- **Tools**: DartPad (for basic testing), Flutter SDK, Android Studio/VS Code

**Reflection:** write a brief note about what you found challenging and what you would like to learn more about in terms of data persistence.

## Knowledge check

1. Which storage option is the best fit for saving a simple dark mode on/off setting?
   - [ ] SQLite
   - [x] SharedPreferences
   - [ ] A REST API
   - [ ] A GridView
   > SharedPreferences is designed for simple key-value data like user settings; SQLite is for structured, growing data sets.

2. Which plugin gives Flutter apps access to a SQLite database?
   - [ ] http
   - [ ] shared_preferences
   - [x] sqflite
   - [ ] path_provider
   > sqflite is the popular SQLite plugin for Flutter used for structured data storage like notes and task lists.

3. What does CRUD stand for?
   - [x] Create, Read, Update, Delete
   - [ ] Compile, Run, Upload, Deploy
   - [ ] Cache, Retrieve, Undo, Download
   - [ ] Connect, Request, Use, Disconnect
   > CRUD — Create, Read, Update, Delete — are the four basic operations for working with stored data.

4. In the SharedPreferences example, what does prefs.getString('text') ?? '' do?
   - [ ] Deletes the saved text
   - [x] Returns the saved string, or an empty string if nothing was saved
   - [ ] Throws an error if the key is missing
   - [ ] Saves an empty string to storage
   > The ?? operator provides a fallback: if no value exists for the key, it returns an empty string instead of null.

