Here’s a consolidated lesson plan for **Week 4: Navigation & Routing** for a single session, including code samples.

---

## **Week 4: Navigation & Routing**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to implement single and multi-screen navigation in Flutter, use the `Navigator` class for routing, and create apps with a drawer and bottom navigation bar.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)

---

### **Lesson Plan Outline**

1. **Introduction to Navigation in Flutter** (15-20 minutes)
   - **Warm-Up Discussion**: Briefly review concepts from previous weeks and introduce the need for navigation in apps (e.g., moving from a login screen to a dashboard).
   - **Lecture**: Explain the `Navigator` class and its methods: `push`, `pop`, and `pushReplacement`. Discuss the importance of navigation for user experience.

2. **Single Screen Navigation** (20-25 minutes)
   - **Demo**: Walk through a simple example of navigating from one screen to another.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: HomeScreen(),
         );
       }
     }

     class HomeScreen extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Home Screen')),
           body: Center(
             child: ElevatedButton(
               onPressed: () {
                 Navigator.push(
                   context,
                   MaterialPageRoute(builder: (context) => SecondScreen()),
                 );
               },
               child: Text('Go to Second Screen'),
             ),
           ),
         );
       }
     }

     class SecondScreen extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Second Screen')),
           body: Center(
             child: ElevatedButton(
               onPressed: () {
                 Navigator.pop(context);
               },
               child: Text('Go Back'),
             ),
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Have students create their own two-screen app where they can navigate back and forth. Ensure they understand how to use `Navigator`.

3. **Multi-Screen Apps with Data Passing** (20-25 minutes)
   - **Lecture**: Explain how to pass data between screens using the `Navigator` class.
   - **Demo**: Show an example of passing a simple message from one screen to another.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: HomeScreen(),
         );
       }
     }

     class HomeScreen extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Home Screen')),
           body: Center(
             child: ElevatedButton(
               onPressed: () {
                 Navigator.push(
                   context,
                   MaterialPageRoute(
                     builder: (context) => SecondScreen(message: 'Hello from Home Screen!'),
                   ),
                 );
               },
               child: Text('Go to Second Screen with Message'),
             ),
           ),
         );
       }
     }

     class SecondScreen extends StatelessWidget {
       final String message;

       SecondScreen({required this.message});

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Second Screen')),
           body: Center(
             child: Text(message, style: TextStyle(fontSize: 24)),
           ),
         );
       }
     }
     ```
   - **Hands-On Activity**: Ask students to create a simple app that passes a personalized message from one screen to another.

4. **Drawer & Bottom Navigation Bar** (30-40 minutes)
   - **Lecture**: Introduce the `Drawer` widget and `BottomNavigationBar` for multi-section navigation.
   - **Demo**: Create an app with a navigation drawer and a bottom navigation bar.
   - **Code Sample for Drawer**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: HomeScreen(),
         );
       }
     }

     class HomeScreen extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Home Screen')),
           drawer: Drawer(
             child: ListView(
               padding: EdgeInsets.zero,
               children: <Widget>[
                 DrawerHeader(
                   decoration: BoxDecoration(color: Colors.blue),
                   child: Text('Menu', style: TextStyle(color: Colors.white, fontSize: 24)),
                 ),
                 ListTile(
                   leading: Icon(Icons.home),
                   title: Text('Home'),
                   onTap: () {
                     Navigator.pop(context);
                   },
                 ),
                 ListTile(
                   leading: Icon(Icons.settings),
                   title: Text('Settings'),
                   onTap: () {
                     Navigator.pop(context);
                   },
                 ),
               ],
             ),
           ),
           body: Center(child: Text('Welcome to the Home Screen')),
         );
       }
     }
     ```
   - **Code Sample for Bottom Navigation Bar**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: BottomNavApp(),
         );
       }
     }

     class BottomNavApp extends StatefulWidget {
       @override
       _BottomNavAppState createState() => _BottomNavAppState();
     }

     class _BottomNavAppState extends State<BottomNavApp> {
       int _currentIndex = 0;
       final List<Widget> _children = [
         Center(child: Text('Home', style: TextStyle(fontSize: 24))),
         Center(child: Text('Search', style: TextStyle(fontSize: 24))),
         Center(child: Text('Profile', style: TextStyle(fontSize: 24))),
       ];

       void onTabTapped(int index) {
         setState(() {
           _currentIndex = index;
         });
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Bottom Navigation Bar')),
           body: _children[_currentIndex],
           bottomNavigationBar: BottomNavigationBar(
             onTap: onTabTapped,
             currentIndex: _currentIndex,
             items: [
               BottomNavigationBarItem(icon: Icon(Icons.home), label: 'Home'),
               BottomNavigationBarItem(icon: Icon(Icons.search), label: 'Search'),
               BottomNavigationBarItem(icon: Icon(Icons.person), label: 'Profile'),
             ],
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Allow students to implement their own navigation using either a drawer or bottom navigation bar.

5. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review navigation techniques, how to pass data between screens, and the use of the drawer and bottom navigation bar.
   - **Q&A Session**: Address any questions or difficulties.
   - **Homework**: Assign students to create a multi-screen app of their choice that includes at least three screens, uses a drawer or bottom navigation, and passes data between screens.

---

### **Assessment & Reflection**
- **Class Participation**: Check for active participation in coding exercises and discussions.
- **Homework Review**: Evaluate students' multi-screen apps in the following session to ensure they understand the concepts.
- **Reflection**: Encourage students to write a brief note on what they learned, challenges they faced, and what they’re excited to implement in future projects.

### **Resources**
- **Documentation**: Flutter Navigation (https://flutter.dev/docs/cookbook/navigation)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code
- **Additional Help**: Links to additional resources and tutorials for deeper understanding.

---

This comprehensive lesson will provide students with a strong understanding of navigation and routing in Flutter, enabling them to create more complex and user-friendly apps.
