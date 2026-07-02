# Working with APIs

**Section:** Flutter & Dart

Make HTTP requests with the http package, handle errors and loading states, and parse complex JSON.

- **Difficulty:** intermediate
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-flutter-working-with-apis`

---

## Week 6: Working with APIs

By the end of this session, you will know how to work with REST APIs in Flutter, make network requests using the `http` package, and display data fetched from an API.

## 1. REST APIs 101 (15–20 min)

Think of apps that fetch data from the internet — weather apps, news apps, social feeds. They all talk to **APIs**.

A **REST API** exposes **endpoints** (URLs) that respond to **HTTP methods**:

- `GET` — read data
- `POST` — create data
- `PUT` — update data
- `DELETE` — remove data

APIs are how your app gets live data from the web instead of hardcoding it.

## 2. Setting Up the http Package (10 min)

Add the `http` package to your project's `pubspec.yaml`:

```yaml
dependencies:
  flutter:
    sdk: flutter
  http: ^0.13.5
```

Then run `flutter pub get` to install the package.

## 3. Making a Simple GET Request (20–25 min)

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

**Your turn:** fetch data from a different endpoint and display it in a `ListView`.

## 4. Handling Errors & Loading States (15–20 min)

Networks fail and requests take time — good apps plan for both:

- Show a **loading indicator** (like `CircularProgressIndicator`) while data is on its way.
- Check `response.statusCode` and handle failures instead of assuming success.
- Give the user feedback when something goes wrong.

In the example above, the body shows a spinner while `_data` is empty and throws an exception when the request fails — build on that pattern with friendlier error messages.

## 5. Parsing Complex JSON (20–25 min)

Real API responses often contain **nested objects and arrays**. Here is an example fetching user records and displaying nested fields:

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

**Your turn:** fetch and display user data or other nested information from a different API.

## 6. Wrap-Up & Homework (10–15 min)

**Homework:** create an app that fetches data from an API of your choice and displays it in a well-formatted `ListView` or `GridView`. Handle loading states and errors.

### Resources

- **Documentation**: Flutter HTTP package (https://pub.dev/packages/http), JSONPlaceholder API (https://jsonplaceholder.typicode.com)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code

**Reflection:** write a short reflection on your experience working with APIs and any challenges you faced.

## Knowledge check

1. Which HTTP method is used to read (fetch) data from a REST API?
   - [ ] POST
   - [x] GET
   - [ ] PUT
   - [ ] DELETE
   > GET requests read data. POST creates, PUT updates, and DELETE removes data.

2. What does a status code of 200 in an HTTP response mean?
   - [ ] The request failed
   - [ ] The server is down
   - [x] The request succeeded
   - [ ] The user is not authorized
   > A 200 status code means the request was successful — that is why the examples check response.statusCode == 200 before using the data.

3. What should your app show the user while it waits for API data to arrive?
   - [ ] A blank screen
   - [ ] An error message
   - [x] A loading indicator such as CircularProgressIndicator
   - [ ] Fake placeholder data with no indication it is fake
   > Showing a loading indicator gives the user feedback that data is on its way instead of leaving them staring at a blank screen.

4. What does json.decode(response.body) do?
   - [ ] Sends JSON data to the server
   - [x] Converts a JSON string into Dart objects (lists and maps)
   - [ ] Encrypts the API response
   - [ ] Validates the user’s form input
   > json.decode parses the JSON text in the response body into Dart data structures you can use in your app.

