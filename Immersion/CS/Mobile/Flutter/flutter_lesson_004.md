Here’s a consolidated lesson plan for **Week 5: Lists & Grids** for a single session, including code samples.

---

## **Week 5: Lists & Grids**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to display data using `ListView` and `GridView`, create custom list items, and fetch and parse JSON data to populate lists.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)
- JSON sample data

---

### **Lesson Plan Outline**

1. **Introduction to Lists in Flutter** (15-20 minutes)
   - **Warm-Up Discussion**: Briefly recap the importance of navigation and ask how lists are used in everyday apps (e.g., contact lists, feed apps).
   - **Lecture**: Explain the use of `ListView` in Flutter for displaying dynamic lists. Discuss the different types of `ListView`: `ListView.builder`, `ListView.separated`, and `ListView.custom`.

2. **Creating a Simple List with ListView** (20-25 minutes)
   - **Demo**: Show how to create a simple list using `ListView`.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: ListViewExample(),
         );
       }
     }

     class ListViewExample extends StatelessWidget {
       final List<String> items = List<String>.generate(20, (i) => "Item $i");

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Simple ListView')),
           body: ListView.builder(
             itemCount: items.length,
             itemBuilder: (context, index) {
               return ListTile(
                 title: Text(items[index]),
               );
             },
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Have students create a `ListView.builder` that displays a list of their favorite movies, books, or any items of their choice.

3. **Customizing List Items** (20-25 minutes)
   - **Lecture**: Discuss how to create more complex list items using `ListTile` and custom widgets. Explain styling and adding icons, images, or custom layouts to list items.
   - **Demo**: Show how to create a custom list item with an image, title, and subtitle.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: CustomListView(),
         );
       }
     }

     class CustomListView extends StatelessWidget {
       final List<Map<String, String>> items = [
         {'title': 'Item 1', 'subtitle': 'Subtitle 1', 'image': 'https://via.placeholder.com/150'},
         {'title': 'Item 2', 'subtitle': 'Subtitle 2', 'image': 'https://via.placeholder.com/150'},
         // Add more items as needed
       ];

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Custom ListView')),
           body: ListView.builder(
             itemCount: items.length,
             itemBuilder: (context, index) {
               return ListTile(
                 leading: Image.network(items[index]['image']!),
                 title: Text(items[index]['title']!),
                 subtitle: Text(items[index]['subtitle']!),
               );
             },
           ),
         );
       }
     }
     ```
   - **Hands-On Activity**: Have students customize their list items by adding images and different styles.

4. **Introduction to Grids in Flutter** (20-25 minutes)
   - **Lecture**: Introduce `GridView` and explain its use cases. Discuss the difference between `GridView.count` and `GridView.builder`.
   - **Demo**: Build a simple grid layout.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: GridViewExample(),
         );
       }
     }

     class GridViewExample extends StatelessWidget {
       final List<String> items = List<String>.generate(20, (i) => "Item $i");

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('GridView Example')),
           body: GridView.builder(
             gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
               crossAxisCount: 2, // Number of columns
               crossAxisSpacing: 10,
               mainAxisSpacing: 10,
             ),
             itemCount: items.length,
             itemBuilder: (context, index) {
               return Container(
                 color: Colors.blueAccent,
                 child: Center(
                   child: Text(
                     items[index],
                     style: TextStyle(color: Colors.white, fontSize: 18),
                   ),
                 ),
               );
             },
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Ask students to create a grid displaying images with captions.

5. **Fetching and Displaying Data from JSON** (30-40 minutes)
   - **Lecture**: Explain how to fetch data from a JSON file or an API using the `http` package. Discuss how to decode JSON and display it in a `ListView`.
   - **Demo**: Show how to fetch and display sample JSON data in a `ListView`.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';
     import 'package:http/http.dart' as http;
     import 'dart:convert';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: JsonListView(),
         );
       }
     }

     class JsonListView extends StatefulWidget {
       @override
       _JsonListViewState createState() => _JsonListViewState();
     }

     class _JsonListViewState extends State<JsonListView> {
       List<dynamic> _data = [];

       @override
       void initState() {
         super.initState();
         fetchData();
       }

       Future<void> fetchData() async {
         final response = await http.get(Uri.parse('https://jsonplaceholder.typicode.com/posts'));
         if (response.statusCode == 200) {
           setState(() {
             _data = json.decode(response.body);
           });
         }
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('JSON ListView')),
           body: _data.isEmpty
               ? Center(child: CircularProgressIndicator())
               : ListView.builder(
                   itemCount: _data.length,
                   itemBuilder: (context, index) {
                     return ListTile(
                       title: Text(_data[index]['title']),
                       subtitle: Text(_data[index]['body']),
                     );
                   },
                 ),
         );
       }
     }
     ```
   - **Hands-On Activity**: Students modify the code to display different JSON data or add more features, like a search bar.

6. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review the use of `ListView`, `GridView`, and fetching JSON data.
   - **Q&A Session**: Address any questions or challenges from students.
   - **Homework**: Assign students to create an app that fetches and displays data from an API or a JSON file. Encourage them to experiment with list and grid layouts.

---

### **Assessment & Reflection**
- **Class Participation**: Check for active engagement in coding exercises.
- **Homework Review**: Evaluate students’ apps in the next session to assess their understanding of lists, grids, and JSON data handling.
- **Reflection**: Encourage students to write a brief note on their experience, challenges, and any new ideas they want to try.

### **Resources**
- **Documentation**: Flutter ListView (https://flutter.dev/docs/cookbook/lists), GridView (https://flutter.dev/docs/cookbook/lists/grid-lists), HTTP package (https://pub.dev/packages/http)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code
- **Additional Help**: Provide links to extra tutorials or JSON resources.

---

This plan introduces students to essential list and grid concepts, ensuring they can create visually appealing, data-driven apps using Flutter.
