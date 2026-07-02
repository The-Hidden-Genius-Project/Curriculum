# User Authentication with SwiftUI and Firebase

**Section:** Swift & iOS Foundations

Build real sign-in and sign-up flows in a SwiftUI app backed by Firebase Authentication.

- **Difficulty:** intermediate
- **Estimated time:** 105 min
- **Labs lesson id:** `mad-swift-firebase-auth`

---

## What You Will Build

This lesson guides you through creating user authentication (sign in and sign up) in a SwiftUI application using Firebase. You will cover setting up Firebase, integrating the Firebase SDK with an Xcode project, and implementing authentication in SwiftUI.

By the end, you will be able to:

- Set up a Firebase project and integrate the Firebase SDK into an Xcode project.
- Create a SwiftUI interface for user sign-in and sign-up.
- Implement Firebase authentication for user sign-in and sign-up.
- Handle authentication states and errors in SwiftUI.

> **In-class materials:** your Innovation Educator will demo each step live in Xcode and share a starter playground/slide deck for this session. The steps below are your reference as you follow along.

### What you need

- A Mac
- An iCloud account
- The latest version of Xcode

## Step 1: Set Up Firebase (15 min)

1. Create a Firebase project at the **Firebase Console**.
2. Add an **iOS app** to the Firebase project.
3. Download the `GoogleService-Info.plist` file and add it to your Xcode project.
4. Enable **Email/Password** authentication in the Firebase Authentication settings.

## Step 2: Integrate the Firebase SDK in Xcode (15 min)

1. Open your Xcode project and set up **CocoaPods** if it is not already installed.
2. Create a `Podfile` and add the Firebase dependencies (`FirebaseAuth`, `FirebaseCore`).
3. Run `pod install` to install the Firebase SDK.
4. Open the `.xcworkspace` file to continue working on the project (not the `.xcodeproj`!).
5. Initialize Firebase in the App struct:

```swift
import SwiftUI
import FirebaseCore

@main
struct MyApp: App {
    init() {
        FirebaseApp.configure()
    }

    var body: some Scene {
        WindowGroup {
            ContentView()
        }
    }
}
```

## Step 3: Create the SwiftUI Interface (20 min)

Design a basic sign-in and sign-up interface using SwiftUI:

- Use `TextField` for email input.
- Use `SecureField` for password input (it hides what the user types).
- Use `Button` for the sign-in and sign-up actions.
- Create **separate views** for sign-in and sign-up.

```swift
TextField("Email", text: $email)
SecureField("Password", text: $password)
Button("Sign In") {
    signIn()
}
```

## Step 4: Implement Firebase Authentication (25 min)

Write the functions that talk to Firebase:

- Handle **sign-up** using `Auth.auth().createUser(withEmail:password:completion:)`.
- Handle **sign-in** using `Auth.auth().signIn(withEmail:password:completion:)`.
- Update the UI based on the authentication state.

```swift
import FirebaseAuth

func signUp(email: String, password: String) {
    Auth.auth().createUser(withEmail: email, password: password) { result, error in
        // handle success or show the error
    }
}

func signIn(email: String, password: String) {
    Auth.auth().signIn(withEmail: email, password: password) { result, error in
        // handle success or show the error
    }
}
```

## Step 5: Handle Authentication States and Errors (10 min)

- Use `@State` and `@ObservedObject` to manage authentication state in your views.
- Display clear **error messages** when authentication fails (wrong password, invalid email, etc.).
- **Redirect** authenticated users to the main app content once they sign in.

## Step 6: Test and Debug (15 min)

- Test the sign-in and sign-up functionality on the **Simulator**.
- Try to break it: wrong passwords, empty fields, badly formatted emails.
- Debug any issues and refine the authentication logic as needed.

When a brand-new user can create an account, sign out, and sign back in — you have shipped real authentication.
