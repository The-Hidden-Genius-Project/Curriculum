# Animations & Custom UI

**Section:** Flutter & Dart

Bring your apps to life with AnimationController, Hero transitions, and custom themes.

- **Difficulty:** advanced
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-flutter-animations-theming`

---

## Week 8: Animations & Custom UI

By the end of this session, you will know how to implement simple animations using Flutter's `AnimationController`, create Hero animations for smoother transitions, and customize your app's UI with theming.

## 1. Animations in Flutter (10–15 min)

Notice the animations in the apps you use — buttons that respond, screens that glide. Animation is a huge part of what makes an app feel polished.

Flutter's animation basics:

- `AnimationController` — drives an animation over a duration.
- `CurvedAnimation` — shapes how the animation accelerates and decelerates.

Use animations to enhance the user experience — not to distract from it.

## 2. A Simple Animation with AnimationController (25–30 min)

This animation continuously changes the size of a widget:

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

**Your turn:** modify the animation to change the color or shape of the widget, and experiment with different durations.

## 3. Hero Animations for Screen Transitions (20–25 min)

**Hero animations** make a widget "fly" smoothly from one screen to the next — a common pattern when transitioning between a list of items and a detailed view. Just give matching widgets the same `tag`:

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

**Your turn:** implement a Hero animation in an app of your choice, such as transitioning from an image gallery to a detailed image view.

## 4. Customizing UI with Themes (25–30 min)

Theming keeps your app's look **cohesive** — colors, fonts, and visual elements defined once and applied everywhere via `ThemeData`:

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

**Your turn:** customize the theme of your app, experimenting with different colors and font styles.

## 5. Wrap-Up & Homework (10–15 min)

**Homework:** create an animated app that includes both simple animations and Hero animations, using a custom theme. Get creative with your designs and animations.

### Resources

- **Documentation**:
  - Animations in Flutter (https://flutter.dev/docs/development/ui/animations)
  - Theming (https://flutter.dev/docs/cookbook/design/themes)
- **Tools**: DartPad (for basic testing), Flutter SDK, Android Studio/VS Code

**Reflection:** write a short reflection on what you enjoyed most about creating animations and any challenges you faced.
