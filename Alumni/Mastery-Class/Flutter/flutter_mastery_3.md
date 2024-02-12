# First Flutter App

Open your flutter app in Visual Studio Code and you'll see a file structure on the left. 

Press Command + P and open main.dart. You should have the following code. 

```dart

import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  // This widget is the root of your application.
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme:
            ColorScheme.fromSeed(seedColor: Color.fromARGB(255, 179, 20, 28)),
        useMaterial3: true,
      ),
      home: Scaffold(
        backgroundColor: Color.fromARGB(255, 255, 255, 255),
        body: Column(
          children: [
            const Center(
              child: Padding(
                padding: EdgeInsets.fromLTRB(24.0, 70, 24, 24),
                child: Column(
                  children: [
                    CircleAvatar(
                      radius: 69,
                      backgroundImage: NetworkImage(
                          "https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                    ),
                    Padding(padding: EdgeInsets.fromLTRB(0, 16, 0, 0)),
                    Divider(
                      height: 20,
                    ),
                    Text(
                      'Abraham Keleta',
                      style: TextStyle(
                        fontSize: 16,
                      ),
                    ),
                    Padding(padding: EdgeInsets.fromLTRB(0, 4, 0, 0)),
                    Divider(
                      height: 20,
                    ),
                    Text(
                      'student',
                      style: TextStyle(
                        fontSize: 16,
                      ),
                    ),
                    Padding(padding: EdgeInsets.fromLTRB(0, 4, 0, 0)),
                    Divider(
                      height: 20,
                    ),
                    Padding(padding: EdgeInsets.fromLTRB(0, 4, 0, 0)),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceAround,
                      children: [
                        Icon(Icons.email),
                        Icon(Icons.phone),
                        Icon(Icons.connected_tv),
                      ],
                    ),
                  ],
                ),
              ),
            ),
            Expanded(
              child: GridView.count(
                primary: false,
                padding: const EdgeInsets.all(20),
                crossAxisSpacing: 10,
                mainAxisSpacing: 10,
                crossAxisCount: 2,
                children: <Widget>[
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.all(8),
                    decoration: const BoxDecoration(
                      borderRadius: BorderRadius.all(Radius.circular(20)),
                      image: DecorationImage(
                        image: NetworkImage("https://developer.apple.com/wwdc23/hero/endframes/p3-startframe-large_2x.jpg"),
                        fit: BoxFit.cover
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}



```
