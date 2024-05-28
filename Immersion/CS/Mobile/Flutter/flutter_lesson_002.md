# Build the Login + Signup UI

Our goal is to understand a few of the basic tools we use to build mobile apps. 

**Widgets** - building blocks of flutter apps, they are akin to lego blocks in that they help construct something bigger by fitting well with each other

#### Key Terms

**Container** - A box container that houses content

**Column** - A box that aligns content vertically. Content flows from top to bottom

**Row** - A box that aligns content horizonatally. Content flows from left to right

**Center** - A box that centers content to the center of the device

**Text** - A box that contains text 

**Textfield** - A box that accepts text from the user like a sign-in form

**Partial** - Content that you link together from another source file

**Abstraction** - Breaking a big problem into smaller problems and bringing them together 


We are going to use this tools to build our first login UI


<img width="333" alt="Screenshot 2024-05-13 at 2 16 50 PM" src="https://github.com/Hgp-GeniusLabs/Curriculum/assets/31968175/e40414e1-8093-4563-8fc3-02feadc83e54">
<img width="320" alt="Screenshot 2024-05-13 at 2 17 09 PM" src="https://github.com/Hgp-GeniusLabs/Curriculum/assets/31968175/a8273baf-c473-4afa-bbfd-9e6415c0e635">


Activity: 

The result of our walkthrough lesson will be these above screenshots. 

1. We will first start of by talking about the basic structure of flutter applications
2. We will go into scaffolds and build widgets. How do they contribute to the screens we create?
3. And then we will slowly walkthrough the app build for each screen, making sure we go over those key terms mentioned above
4. Things to consider, why is hierarchy important when building flutter apps.
5. Which of the widgets are responsible for the flow of widgets?
6. What's the importance of a scaffold and why didn't we not add an App for Login and Signup Screens?


### Initialize the App

We want to make sure we are running a Material App, you can follow on how to initiate the app below: 

```dart

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'package:instagram/screens/login_screen.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
      home: ScreenUtilInit(designSize: Size(375, 812), child: LoginScreen()),
    );
  }
}
```

This above code will give you an error because you do not yet have a LoginScreen page. We will go and add the content for the login screen below: 

This should include the Text input field, and buttons to submit the data. No databse yet to save the content. 



# Video 1

### Table of contents
1. Login Page
2. Sign Up Page



## Login Page

#### packagees

- ScreenUtil (https://pub.dev/packages/flutter_screenutil/install)
- Firefase Auth (https://pub.dev/packages/firebase_auth/install)

You need to add those two packages to your pubspec.yaml file below cupertino_icons: ^1.0.6

```dart

cupertino_icons: ^1.0.6
flutter_screenutil: ^5.9.1
firebase_auth: ^4.19.5

```

- Start by creating a Login Screen file (login_screen.dart)

- Import the packages needed. 

```dart

import 'package:flutter/material.dart';
import 'package:flutter_screenutil/flutter_screenutil.dart';
import 'package:your_application_name/firebase_service/firebase_auth.dart';

```

- Initialize the state of the application by typing St and then autocompleting StatefulWidget

```dart

class MyWidget extends StatefulWidget {
  const MyWidget({super.key});

  @override
  State<MyWidget> createState() => _MyWidgetState();
}

class _MyWidgetState extends State<MyWidget> {
  @override
  Widget build(BuildContext context) {
    return const Placeholder();
  }
}


```

You will get a default version of a statefulwidget class that you then need to update MyWidget into LoginScreen, everywhere you see it above. 

Result after updating the class name

```dart

class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});

  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  @override
  Widget build(BuildContext context) {
    return const Placeholder();
  }
}

```


Instead of returning a Placeholder class, we are going to return a Scaffold(), which is predetermined structure of a flutter app (with appbar, body, etc). 



```dart

class _LoginScreenState extends State<LoginScreen> {
  @override
  Widget build(BuildContext context) {
    return Scaffold();
  }
}

```

We are going to then move on and add a safe area for the content and wrap it with a column so we can align our content of the login page vertically. 

We are also adding our local variables which will store the users email and password as they input the data. 

```dart

class _LoginScreen extends State<MyWidget> {

  // User data

  final email = TextEditingController();
  FocusNode email_F = FocusNode();

  final password = TextEditingController();
  FocusNode password_F = FocusNode();
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // any content that we will have for this screen will go here. 
          ],
        ),
      ),
    );
  }
}

```


First we are going to add a sized box and center widget for the logo: 

```dart

class _LoginScreen extends State<MyWidget> {

  // User data

  final email = TextEditingController();
  FocusNode email_F = FocusNode();

  final password = TextEditingController();
  FocusNode password_F = FocusNode();
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // any content that we will have for this screen will go here.
            SizedBox(
              width: 96.w,
              height: 100.h,
            ),
            Center(
              child: Image.asset("images/logo.jpg"),
            ),
            SizedBox(height: 120.h),
          ],
        ),
      ),
    );
  }
}

```


Next we are going to create a custom Textfield widget that will be responsible for interacting with the user to login. 

When you first enter the function, you should receive an error. 



```dart

class _LoginScreen extends State<MyWidget> {

  // User data

  final email = TextEditingController();
  FocusNode email_F = FocusNode();

  final password = TextEditingController();
  FocusNode password_F = FocusNode();
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Column(
          children: [
            // any content that we will have for this screen will go here.
            SizedBox(
              width: 96.w,
              height: 100.h,
            ),
            Center(
              child: Image.asset("images/logo.jpg"),
            ),
            SizedBox(height: 120.h),
            Textfield(email, Icons.email, 'Email', email_F),
          ],
        ),
      ),
    );
  }
}

// We need to define and create the function below:



Widget Textfield(TextEditingController controller, IconData icon, String type,
      FocusNode focus) {
    return Container(
      child: Padding(
        padding: EdgeInsets.symmetric(horizontal: 10.w),
        child: TextField(
          style: TextStyle(fontSize: 18.sp, color: Colors.black),
          controller: controller,
          focusNode: focus,
          decoration: InputDecoration(
              hintText: type,
              prefixIcon: Icon(icon,
                  color: focus.hasFocus ? Colors.black : Colors.grey),
              contentPadding:
                  EdgeInsets.symmetric(horizontal: 15.w, vertical: 15.h),
              enabledBorder: OutlineInputBorder(
                borderRadius: BorderRadius.circular(5.r),
                borderSide: BorderSide(
                  color: Colors.grey,
                  width: 2.w,
                ),
              ),
              focusedBorder: OutlineInputBorder(
                  borderRadius: BorderRadius.circular(5.r),
                  borderSide: BorderSide(
                    color: Colors.black,
                    width: 2.w,
                  ))),
        ),
      ),
    );
  }


```



































