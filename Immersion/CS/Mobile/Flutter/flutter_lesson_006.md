Here is a consolidated lesson plan for **Week 7: Local Storage & Persistence** for a single session, including code samples.

---

## **Week 7: Local Storage & Persistence**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to use `SharedPreferences` and `SQLite` to implement local storage in Flutter and will be able to build a basic app that persists data across sessions.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)

---

### **Lesson Plan Outline**

1. **Introduction to Local Storage** (10-15 minutes)
   - **Warm-Up Discussion**: Ask students if they’ve used apps that save data (e.g., saving user preferences or notes) and discuss why local storage is important.
   - **Lecture**: Explain the difference between `SharedPreferences` (for simple key-value storage) and `SQLite` (for more complex, structured data storage). Discuss use cases for each.

---

2. **Using `SharedPreferences` for Key-Value Storage** (25-30 minutes)
   - **Demo**: Show how to use `SharedPreferences` to save and retrieve simple data like user settings or preferences.
   - **Code Sample**:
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
   - **Guided Practice**: Have students modify the code to save additional user preferences, such as a dark mode setting.

---

3. **Using `SQLite` for Structured Data Storage** (35-40 minutes)
   - **Lecture**: Explain the use of `sqflite` (a popular SQLite plugin for Flutter) for more complex data storage, such as saving notes or a list of tasks.
   - **Demo**: Show how to set up and use `sqflite` to create, read, update, and delete (CRUD) data in a simple notes app.
   - **Code Sample**:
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
   - **Guided Practice**: Encourage students to extend the notes app by adding features like deleting notes or updating existing ones.

---

4. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review the differences between `SharedPreferences` and `SQLite` and discuss when to use each.
   - **Q&A Session**: Address any questions or difficulties.
   - **Homework**: Assign students to create a basic app using `SharedPreferences` or `SQLite`. For example, a task management app where they can add, update, and delete tasks. Encourage them to explore additional features like sorting or filtering data.

---

### **Assessment & Reflection**
- **Class Participation**: Check for active engagement during the live coding and discussions.
- **Homework Review**: Evaluate students’ apps in the next session to ensure they understand how to implement local storage.
- **Reflection**: Ask students to write a brief note about what they found challenging and what they would like to learn more about in terms of data persistence.

### **Resources**
- **Documentation**: 
  - `SharedPreferences` (https://pub.dev/packages/shared_preferences)
  - `sqflite` (https://pub.dev/packages/sqflite)
- **Tools**: DartPad (for basic testing), Flutter SDK, Android Studio/VS Code
- **Additional Help**: Links to extra tutorials or community forums for troubleshooting and best practices.

---

This session introduces students to local storage options in Flutter and provides practical exercises to solidify their understanding, preparing them to build apps that can save and manage data efficiently.
