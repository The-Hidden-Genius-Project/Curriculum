# Navigation & Routing

**Section:** Flutter & Dart

Move between screens with Navigator, pass data across routes, and add drawers and bottom navigation bars.

- **Difficulty:** intermediate
- **Estimated time:** 120 min
- **Labs lesson id:** `mad-flutter-navigation-routing`

---

## Week 4: Navigation & Routing

By the end of this session, you will know how to implement single and multi-screen navigation in Flutter, use the `Navigator` class for routing, and create apps with a drawer and bottom navigation bar.

## 1. Why Navigation Matters (15–20 min)

Real apps have more than one screen — think of moving from a login screen to a dashboard. Flutter's `Navigator` class manages a stack of screens with three key methods:

- `push` — go to a new screen (stack it on top).
- `pop` — go back (remove the top screen).
- `pushReplacement` — swap the current screen for a new one.

Good navigation is central to good user experience.

## 2. Navigating Between Two Screens (20–25 min)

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

**Your turn:** create your own two-screen app where you can navigate back and forth.

## 3. Passing Data Between Screens (20–25 min)

Screens often need data from the screen before them. Pass it through the destination widget's constructor:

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

**Your turn:** create a simple app that passes a personalized message from one screen to another.

## 4. Drawer & Bottom Navigation Bar (30–40 min)

For apps with multiple sections, use a `Drawer` (slide-out menu) or a `BottomNavigationBar` (tabs along the bottom).

**Drawer example:**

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

**Bottom navigation bar example:**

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

**Your turn:** implement your own navigation using either a drawer or a bottom navigation bar.

## 5. Wrap-Up & Homework (10–15 min)

**Homework:** create a multi-screen app of your choice that includes **at least three screens**, uses a drawer or bottom navigation, and passes data between screens.

### Resources

- **Documentation**: Flutter Navigation (https://flutter.dev/docs/cookbook/navigation)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code

**Reflection:** write a brief note on what you learned, challenges you faced, and what you're excited to implement in future projects.
