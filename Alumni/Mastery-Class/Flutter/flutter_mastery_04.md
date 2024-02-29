<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>

# Flutter - Profile App

### Objective
We are going to create a social media profile app, that has username, name and some icons. 

This what it will look like. 

<img width="479" alt="Screenshot 2024-02-29 at 11 59 13 AM" src="https://github.com/Hgp-GeniusLabs/Curriculum/assets/9057839/25046796-8145-4b1e-b750-68da8828f27a">

code below

-------



```dart

import 'package:flutter/material.dart';
import 'package:flutter_social_button/flutter_social_button.dart';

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
      theme: ThemeData(
  
        colorScheme: ColorScheme.fromSeed(seedColor: Colors.deepPurple),
        useMaterial3: true,
      ),
      home: const MyHomePage(title: 'Flutter Demo Home Page'),
    );
  }
}

class MyHomePage extends StatefulWidget {
  const MyHomePage({super.key, required this.title});
  final String title;

  @override
  State<MyHomePage> createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  int _counter = 0;

  void _incrementCounter() {
    setState(() {
      _counter++;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Card(
              child: Padding(
                padding: EdgeInsets.all(40.0),
                child: Column(
                  children: <Widget>[
                    CircleAvatar(
                      radius: 60,
                      backgroundImage: NetworkImage("https://media.licdn.com/dms/image/D5603AQGZO05BQvz6GA/profile-displayphoto-shrink_800_800/0/1694135037584?e=2147483647&v=beta&t=pywzTsO_l-pqM4WxwEo2JG1nSoddMrKTQzphjlH5_2Q"),
                    ),
                    Padding(padding: EdgeInsets.fromLTRB(0, 30, 0, 0)),
                    Divider(height: 5),
                    Padding(padding: EdgeInsets.fromLTRB(0, 30, 0, 0)),
                    Text("Abraham Keleta"),
                    Padding(padding: EdgeInsets.fromLTRB(0, 30, 0, 0)),
                    Divider(height: 5),
                    Padding(padding: EdgeInsets.fromLTRB(0, 30, 0, 0)),
                    Text('@abrahamkeleta'),
                  ],
                ),
              ),
            ),
            Padding(padding: EdgeInsets.fromLTRB(0, 30, 0, 0)),
            Row(
                mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                children: [
                  FlutterSocialButton(
                    onTap: () {},
                    mini: true,
                  ),
                  FlutterSocialButton(
                    onTap: () {},
                    mini: true,
                    buttonType: ButtonType.facebook,
                  ),
                  FlutterSocialButton(
                    onTap: () {},
                    mini: true,
                    buttonType: ButtonType.google,
                  ),
                  FlutterSocialButton(
                    onTap: () {
                      print('hello world!');
                    },
                    mini: true,
                    buttonType: ButtonType.phone,
                  ),
                ],
              )
          ],
        ),
      ),// This trailing comma makes auto-formatting nicer for build methods.
    );
  }
}

```

### Takeaway
1. How do these widgets operate? Column, Scaffold, Row
2. What does the Const key do?
3. What's the importance of importing packages?
