Here is a consolidated lesson plan for **Week 6: Working with APIs** for a single session, including code samples.

---

## **Week 6: Working with APIs**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to work with REST APIs in Flutter, make network requests using the `http` package, and display data fetched from an API in a Flutter app.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)
- Example API URLs (e.g., https://jsonplaceholder.typicode.com)

---

### **Lesson Plan Outline**

1. **Introduction to REST APIs** (15-20 minutes)
   - **Warm-Up Discussion**: Ask students if they have used any apps that fetch data from the internet (e.g., weather apps, news apps) and discuss what an API is.
   - **Lecture**: Explain the basics of REST APIs, endpoints, and HTTP methods like `GET`, `POST`, `PUT`, and `DELETE`. Highlight how APIs are used in app development to fetch data from the web.

2. **Setting Up the `http` Package in Flutter** (10 minutes)
   - **Demo**: Walk students through adding the `http` package to their Flutter project.
   - **Code Sample**: Add the `http` package to `pubspec.yaml`:
     ```yaml
     dependencies:
       flutter:
         sdk: flutter
       http: ^0.13.5
     ```
   - **Hands-On Activity**: Guide students to run `flutter pub get` to install the package.

3. **Making a Simple GET Request** (20-25 minutes)
   - **Lecture**: Explain how to make a `GET` request using the `http` package and handle the response.
   - **Demo**: Show how to fetch data from a simple API.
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
           home: ApiExample(),
         );
       }
     }

     class ApiExample extends StatefulWidget {
       @override
       _ApiExampleState createState() => _ApiExampleState();
     }

     class _ApiExampleState extends State<ApiExample> {
       List<dynamic> _data = [];

       Future<void> fetchData() async {
         final response = await http.get(Uri.parse('https://jsonplaceholder.typicode.com/posts'));
         if (response.statusCode == 200) {
           setState(() {
             _data = json.decode(response.body);
           });
         } else {
           throw Exception('Failed to load data');
         }
       }

       @override
       void initState() {
         super.initState();
         fetchData();
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('API Example')),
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
   - **Guided Practice**: Have students fetch data from a different endpoint and display it in a `ListView`.

4. **Handling API Errors & Loading States** (15-20 minutes)
   - **Lecture**: Discuss the importance of handling errors and providing user feedback during data loading.
   - **Demo**: Modify the existing app to show a loading indicator and handle potential errors.
   - **Code Sample**:
     ```dart
     @override
     Widget build(BuildContext context) {
       return Scaffold(
         appBar: AppBar(title: Text('API Example')),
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
     ```

5. **Parsing and Using Complex JSON Data** (20-25 minutes)
   - **Lecture**: Explain how to parse more complex JSON data that includes nested objects or arrays.
   - **Demo**: Show how to parse complex JSON structures and display the data in a structured way.
   - **Code Sample**:
     ```dart
     // Example of parsing complex JSON with nested objects
     Future<void> fetchComplexData() async {
       final response = await http.get(Uri.parse('https://jsonplaceholder.typicode.com/users'));
       if (response.statusCode == 200) {
         List<dynamic> users = json.decode(response.body);
         setState(() {
           _data = users;
         });
       } else {
         throw Exception('Failed to load users');
       }
     }

     // Example ListView to display nested user data
     @override
     Widget build(BuildContext context) {
       return Scaffold(
         appBar: AppBar(title: Text('Users List')),
         body: _data.isEmpty
             ? Center(child: CircularProgressIndicator())
             : ListView.builder(
                 itemCount: _data.length,
                 itemBuilder: (context, index) {
                   return ListTile(
                     title: Text(_data[index]['name']),
                     subtitle: Text('Email: ${_data[index]['email']}'),
                     trailing: Text('Phone: ${_data[index]['phone']}'),
                   );
                 },
               ),
       );
     }
     ```
   - **Hands-On Activity**: Challenge students to fetch and display user data or other nested information from a different API.

6. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review making network requests, handling JSON data, and displaying the data in a list format.
   - **Q&A Session**: Address any questions or challenges from students.
   - **Homework**: Assign students to create an app that fetches data from an API of their choice and displays it in a well-formatted `ListView` or `GridView`. Encourage them to handle loading states and errors.

---

### **Assessment & Reflection**
- **Class Participation**: Check for active engagement during the live coding and discussions.
- **Homework Review**: Evaluate students' apps in the next session to ensure they understand how to make API calls and handle data.
- **Reflection**: Ask students to write a short reflection on their experience working with APIs and any challenges they faced.

### **Resources**
- **Documentation**: Flutter HTTP package (https://pub.dev/packages/http), JSONPlaceholder API (https://jsonplaceholder.typicode.com)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code
- **Additional Help**: Links to API documentation and example tutorials for further practice.

---

This session equips students with essential skills for working with APIs in Flutter, preparing them for real-world app development.
