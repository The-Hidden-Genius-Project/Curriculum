Here is a consolidated lesson plan for **Week 8: Animations & Custom UI** for a single session, including code samples.

---

## **Week 8: Animations & Custom UI**

### **Session Duration**
- **90-120 minutes** (adjust based on your schedule)

---

### **Session Objective**
By the end of the session, students will understand how to implement simple animations using Flutter’s `AnimationController`, create Hero animations for smoother transitions, and customize the app’s UI with theming.

---

### **Materials Needed**
- Computers with Flutter installed
- Projector/whiteboard
- Sample code snippets
- Internet access (for live coding and troubleshooting)

---

### **Lesson Plan Outline**

1. **Introduction to Animations in Flutter** (10-15 minutes)
   - **Warm-Up Discussion**: Ask students if they’ve noticed animations in apps and discuss the impact of animations on user experience.
   - **Lecture**: Explain the basics of animations in Flutter, including `AnimationController` and `CurvedAnimation`. Discuss when to use animations to enhance user experience.

---

2. **Creating a Simple Animation Using `AnimationController`** (25-30 minutes)
   - **Demo**: Walk students through creating a simple animation that changes the size of a widget.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: AnimationExample(),
         );
       }
     }

     class AnimationExample extends StatefulWidget {
       @override
       _AnimationExampleState createState() => _AnimationExampleState();
     }

     class _AnimationExampleState extends State<AnimationExample> with SingleTickerProviderStateMixin {
       late AnimationController _controller;
       late Animation<double> _animation;

       @override
       void initState() {
         super.initState();
         _controller = AnimationController(
           duration: Duration(seconds: 2),
           vsync: this,
         )..repeat(reverse: true);
         _animation = Tween<double>(begin: 50, end: 200).animate(_controller);
       }

       @override
       void dispose() {
         _controller.dispose();
         super.dispose();
       }

       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Simple Animation')),
           body: Center(
             child: AnimatedBuilder(
               animation: _animation,
               builder: (context, child) {
                 return Container(
                   width: _animation.value,
                   height: _animation.value,
                   color: Colors.blue,
                 );
               },
             ),
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Have students modify the animation to change the color or shape of the widget and experiment with different durations.

---

3. **Hero Animations for Screen Transitions** (20-25 minutes)
   - **Lecture**: Explain how Hero animations work in Flutter to create smooth transitions between screens. Discuss common use cases, such as transitioning between a list of items and a detailed view.
   - **Demo**: Create a simple Hero animation example.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           home: FirstScreen(),
         );
       }
     }

     class FirstScreen extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('First Screen')),
           body: Center(
             child: GestureDetector(
               onTap: () {
                 Navigator.push(
                   context,
                   MaterialPageRoute(builder: (context) => SecondScreen()),
                 );
               },
               child: Hero(
                 tag: 'hero-example',
                 child: Container(
                   width: 100,
                   height: 100,
                   color: Colors.red,
                 ),
               ),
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
             child: Hero(
               tag: 'hero-example',
               child: Container(
                 width: 300,
                 height: 300,
                 color: Colors.red,
               ),
             ),
           ),
         );
       }
     }
     ```
   - **Hands-On Activity**: Challenge students to implement Hero animations in an app of their choice, such as transitioning from an image gallery to a detailed image view.

---

4. **Customizing UI with Themes** (25-30 minutes)
   - **Lecture**: Discuss the importance of theming for a cohesive user experience. Explain how to customize colors, fonts, and other visual elements using `ThemeData`.
   - **Demo**: Show how to set up a global theme for the app.
   - **Code Sample**:
     ```dart
     import 'package:flutter/material.dart';

     void main() => runApp(MyApp());

     class MyApp extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return MaterialApp(
           theme: ThemeData(
             primaryColor: Colors.teal,
             accentColor: Colors.orange,
             textTheme: TextTheme(
               bodyText1: TextStyle(fontSize: 18, color: Colors.black),
               headline1: TextStyle(fontSize: 24, fontWeight: FontWeight.bold),
             ),
           ),
           home: ThemeExample(),
         );
       }
     }

     class ThemeExample extends StatelessWidget {
       @override
       Widget build(BuildContext context) {
         return Scaffold(
           appBar: AppBar(title: Text('Custom Theme')),
           body: Center(
             child: Column(
               mainAxisAlignment: MainAxisAlignment.center,
               children: [
                 Text('This is a themed text', style: Theme.of(context).textTheme.bodyText1),
                 SizedBox(height: 20),
                 ElevatedButton(
                   onPressed: () {},
                   child: Text('Themed Button'),
                 ),
               ],
             ),
           ),
         );
       }
     }
     ```
   - **Guided Practice**: Encourage students to customize the theme of their app, experimenting with different colors and font styles.

---

5. **Wrap-Up & Homework Assignment** (10-15 minutes)
   - **Recap Key Concepts**: Review the different types of animations and how theming enhances the look and feel of an app.
   - **Q&A Session**: Address any questions or difficulties.
   - **Homework**: Assign students to create an animated app that includes both simple animations and Hero animations, using a custom theme. Encourage them to get creative with their designs and animations.

---

### **Assessment & Reflection**
- **Class Participation**: Check for active engagement during the live coding exercises and discussions.
- **Homework Review**: Evaluate students' animated apps in the next session to assess their understanding of animations and theming.
- **Reflection**: Ask students to write a short reflection on what they enjoyed most about creating animations and any challenges they faced.

### **Resources**
- **Documentation**: 
  - Animations in Flutter (https://flutter.dev/docs/development/ui/animations)
  - Theming (https://flutter.dev/docs/cookbook/design/themes)
- **Tools**: DartPad (for basic testing), Flutter SDK, Android Studio/VS Code
- **Additional Help**: Links to animation libraries or community forums for extra support.

---

This session equips students with the skills to create engaging and visually appealing apps using animations and custom themes in Flutter.
