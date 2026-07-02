# Lists & Grids

**Section:** Flutter & Dart

Display dynamic data with ListView and GridView, customize list items, and populate lists from JSON.

- **Difficulty:** intermediate
- **Estimated time:** 120 min
- **Labs lesson id:** `mad-flutter-lists-grids`

---

## Week 5: Lists & Grids

By the end of this session, you will know how to display data using `ListView` and `GridView`, create custom list items, and fetch and parse JSON data to populate lists.

## 1. Lists in Flutter (15–20 min)

Lists are everywhere in apps — contact lists, feeds, message threads. Flutter's `ListView` displays dynamic lists efficiently. There are several flavors:

- `ListView.builder` — builds items lazily as they scroll into view (best for long lists).
- `ListView.separated` — like builder, with separators between items.
- `ListView.custom` — full control for advanced cases.

## 2. A Simple ListView (20–25 min)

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

**Your turn:** create a `ListView.builder` that displays a list of your favorite movies, books, or any items of your choice.

## 3. Customizing List Items (20–25 min)

`ListTile` supports icons, images, titles, and subtitles — or you can build fully custom item widgets:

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

**Your turn:** customize your list items by adding images and different styles.

## 4. Grids with GridView (20–25 min)

When items belong in a grid (photo galleries, product catalogs), use `GridView`. The two common constructors are `GridView.count` (fixed column count, simple) and `GridView.builder` (lazy, for larger data sets):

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

**Your turn:** create a grid displaying images with captions.

## 5. Fetching and Displaying JSON Data (30–40 min)

Real apps show real data. Fetch JSON from an API with the `http` package, decode it, and feed it to a `ListView`:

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

**Your turn:** modify the code to display different JSON data, or add more features like a search bar.

## 6. Wrap-Up & Homework (10–15 min)

**Homework:** create an app that fetches and displays data from an API or a JSON file. Experiment with both list and grid layouts.

### Resources

- **Documentation**: Flutter ListView (https://flutter.dev/docs/cookbook/lists), GridView (https://flutter.dev/docs/cookbook/lists/grid-lists), HTTP package (https://pub.dev/packages/http)
- **Tools**: DartPad, Flutter SDK, Android Studio/VS Code

**Reflection:** write a brief note on your experience, challenges, and any new ideas you want to try.
