# Flutter Basics: Widgets and Layouts

**Section:** Flutter & Dart

Understand Flutter architecture, stateless vs. stateful widgets, and build your first UI layouts.

- **Difficulty:** beginner
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-flutter-basics-widgets`

---

## Week 2: Flutter Basics

By the end of this session, you will understand Flutter's architecture, the difference between stateless and stateful widgets, and how to create basic UI layouts.

## 1. Flutter Architecture (15–20 min)

In Flutter, **everything is a widget**. Key ideas:

- The **widget tree** — your entire UI is a tree of widgets nested inside each other.
- **Material Design** — Flutter ships with a rich set of pre-built, Google-designed UI components.
- The **app lifecycle** and the roles of **stateless** and **stateful** widgets:
  - A **StatelessWidget** never changes once built (like a label).
  - A **StatefulWidget** can change over time in response to user actions or data (like a counter).

## 2. Creating Your First Flutter App (20–30 min)

Create a basic "Hello World" app. Pay attention to:

- The structure of a Flutter project, especially `main.dart`.
- How to run the app on an emulator or a physical device.

```dart
import 'package:flutter/material.dart';

void main() => runApp(MyApp());

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: Scaffold(
        appBar: AppBar(title: Text('Hello Flutter')),
        body: Center(child: Text('Hello, World!')),
      ),
    );
  }
}
```

Run it, then trace the code: `runApp` starts the app, `MaterialApp` sets up Material Design, `Scaffold` gives you the basic page structure, and every visible element is a widget.

## 3. Layouts and UI Elements (30–40 min)

The core layout widgets:

- `Container` — a box you can size, color, and decorate.
- `Column` — stacks children vertically.
- `Row` — lines children up horizontally.
- `Padding` and margins — add breathing room around widgets.

**Practice:** build a simple profile page layout using a `Column` and `Row` — for example, an avatar, a name, and a row of stats. Then create a static UI of your own that uses **at least three different layout widgets**.

Good UIs are responsive and clean — think about spacing and alignment as you build, not after.

## 4. Wrap-Up & Homework (10–15 min)

**Homework:** design a static UI for a simple app (e.g., a profile page or a layout with text and images). Use at least three different layout elements and practice customizing widgets.

### Resources

- **Documentation**: Flutter Widget Catalog (https://flutter.dev/docs/development/ui/widgets)
- **Tools**: Android Studio/VS Code, Flutter SDK

**Reflection:** write a brief note about what you learned, any challenges you faced, and one thing you'd like to understand better.
