# Introduction to Flutter & Dart

**Section:** Flutter & Dart

Set up your Flutter development environment and write your first Dart programs in DartPad.

- **Difficulty:** beginner
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-flutter-intro-dart`

---

## Week 1: Introduction to Flutter & Dart

By the end of this session, you will understand the basics of mobile app development, have your development environment set up, and write simple Dart code.

## 1. Mobile App Development 101 (15–20 min)

Think about your favorite mobile apps. What makes them effective or enjoyable?

The mobile app ecosystem is split between **iOS and Android** — and normally, building for both means writing two separate apps. **Cross-platform development** changes that. **Flutter** is a powerful framework because it can create apps for both platforms with a **single codebase**. Many successful apps you already use were built with Flutter.

## 2. Setting Up Your Development Environment (30–40 min)

Follow these steps carefully:

1. Download and install the **Flutter SDK**.
2. Set up an IDE — **Android Studio** or **VS Code**.
3. Once everything is installed, verify your setup by running:

```bash
flutter doctor
```

`flutter doctor` checks your installation and tells you if anything is missing. If you hit issues, don't struggle silently — ask for help and troubleshoot step by step.

## 3. Dart Basics (30–40 min)

Dart is the programming language Flutter uses. You can experiment instantly at **DartPad** (https://dartpad.dev) — no installation needed.

Core concepts to practice:

- **Variables** and **data types**
- **Control flow** (if-else statements)
- **Functions**

Try these in DartPad:

**Print "Hello, World!":**

```dart
void main() {
  print('Hello, World!');
}
```

**Basic arithmetic:**

```dart
void main() {
  int a = 7;
  int b = 3;
  print(a + b);
  print(a * b);
}
```

**A function to check if a number is even or odd:**

```dart
void main() {
  print(evenOrOdd(4)); // even
  print(evenOrOdd(9)); // odd
}

String evenOrOdd(int number) {
  if (number % 2 == 0) {
    return 'even';
  } else {
    return 'odd';
  }
}
```

## 4. Wrap-Up & Homework (10–15 min)

Dart is the foundation of everything you will build in Flutter — get comfortable with it now and the rest of the unit gets easier.

**Homework:** write a short Dart program of your own, such as a basic arithmetic calculator or a number guessing game. When you get stuck, troubleshoot first, then explore the Flutter documentation.

### Resources

- **Documentation**: Flutter (https://flutter.dev/docs) and Dart (https://dart.dev/guides)
- **Tools**: DartPad (https://dartpad.dev), Flutter SDK, Android Studio/VS Code

**Reflection:** write a brief note on what you learned, any challenges you faced, and what you're excited to learn next.
