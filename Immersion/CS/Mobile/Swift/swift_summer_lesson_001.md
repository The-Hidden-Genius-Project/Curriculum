<img src="https://github.com/Hgp-GeniusLabs/Curriculum/blob/10734f2c827128dde773ea4f266d154d46977866/Org-Wide/Assets/hgp_logo_original.png" width="150"/>


# Lession 1: Creating User Authentication with SwiftUI and Firebase
## Objectives: 
This lesson guides geniuses through the process of creating user authentication (sign in and sign up) in a SwiftUI application using Firebase. 
The session will cover setting up Firebase, integrating Firebase SDK with an Xcode project, and implementing authentication using SwiftUI.
### Geniueses will be able to:
- Set up a Firebase project and integrate Firebase SDK into an Xcode project.
- Create a SwiftUI interface for user sign-in and sign-up.
- Implement Firebase authentication for user sign-in and sign-up.
- Handle authentication states and errors in SwiftUI.
### Material and Prep:
- Mac
- i-cloud Account
- lastest version of xcode

### Key Terms: 
- **:**

## Learning Time and Duration:
### Introduction (5 min)

- Brief overview of SwiftUI, Firebase, and the importance of user authentication.

### Setting Up Firebase (15 min)

- Guide students to create a Firebase project at Firebase Console.
- Add an iOS app to the Firebase project.
- Download the GoogleService-Info.plist file and add it to the Xcode project.
- Enable Email/Password authentication in Firebase Authentication settings.

### Integrating Firebase SDK in Xcode (15 min)

- Open the Xcode project and set up CocoaPods if not already installed.
- Create a Podfile and add Firebase dependencies (FirebaseAuth, FirebaseCore).
- Run pod install to install the Firebase SDK.
- Open the .xcworkspace file to continue working on the project.
- Initialize Firebase in the App struct using FirebaseApp.configure().

### Creating SwiftUI Interface (20 min)

- Design a basic sign-in and sign-up interface using SwiftUI.
- Use TextField for email input, SecureField for password input, and Button for actions.
- Create separate views for sign-in and sign-up.

### Implementing Firebase Authentication (25 min)

- Write a function to handle user sign-up using Auth.auth().createUser(withEmail:password:completion:).
- Write a function to handle user sign-in using Auth.auth().signIn(withEmail:password:completion:).
- Handle authentication states and update the UI accordingly.

### Handling Authentication States and Errors (10 min)

- Use @State and @ObservedObject to manage authentication states.
- Display error messages for authentication failures.
- Redirect authenticated users to the main app content.

### Testing and Debugging (15 min)

- Test the sign-in and sign-up functionalities on the Simulator.
- Debug any issues and refine the authentication logic as needed.
