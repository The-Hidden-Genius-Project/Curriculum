# Installing and Setting Up Xcode and Swift

**Section:** Swift & iOS Foundations

Install Xcode, learn your way around its interface, and write and run your first Swift program.

- **Difficulty:** beginner
- **Estimated time:** 70 min
- **Labs lesson id:** `mad-swift-xcode-setup`

---

## Welcome to iOS Development

In this lesson you will set up everything you need to build apps for Apple devices. By the end you will be able to:

1. Download and install Xcode from the Mac App Store.
2. Set up Xcode for the first time.
3. Create a new Swift project in Xcode.
4. Understand the basic components of the Xcode interface.
5. Write and run a basic Swift program.

> **In-class materials:** your Innovation Educator will walk through this setup with a slide deck and screenshot guide showing each Xcode screen. Follow along on your own Mac as each step is demonstrated.

### What you need

- A Mac
- An iCloud account
- The latest version of Xcode

### Key terms

- **Xcode** — an integrated development environment (IDE) created by Apple for developing software for macOS, iOS, iPadOS, watchOS, and tvOS.
- **Swift** — a programming language developed by Apple. It is designed to be safe, fast, and expressive, and is used primarily for developing apps for Apple's platforms.
- **Toolbar** — you'll use this to check the project's status, to hide and show the other window areas and, most importantly, build and run your app from the big "Play" button! If you don't see the toolbar, you can bring it back by selecting "Show Toolbar" from the View menu at the very top of the screen.
- **Editor** — this is where you'll edit your project files, whether source code, user interface items, or app configuration. Most developers always keep the editor area visible while they're working.
- **Navigator** — you'll use this to move around your project; this is where you select which file to open in the editor by clicking it.
- **Inspector** — you'll use this to find out more details about the item currently selected or displayed in the editor; you'll use this area especially when you're editing user interface files in Interface Builder.

## Step 1: Download and install Xcode (10 min)

1. Open the **Mac App Store**.
2. Search for **"Xcode"** and download it.
3. Check the system requirements and make sure you have enough storage — Xcode is a large download.
4. Install Xcode on your Mac.

## Step 2: Set up Xcode for the first time (10 min)

1. Open Xcode after installation finishes.
2. Accept the license agreement and install any additional components if prompted.
3. Take a look at the **Welcome screen** — this is your starting point for creating and opening projects.

## Step 3: Create a new Swift project (15 min)

1. From the Welcome screen, select **"Create a new Xcode project."**
2. Choose a template for the project (e.g., a simple App / Single View App template).
3. Enter the project details: Product Name, Team, Organization Name, Organization Identifier — with **Language set to Swift** and the User Interface set to SwiftUI or UIKit.
4. Explore the project structure, including the folders and files Xcode creates by default.

## Step 4: Explore the Xcode interface (15 min)

Get familiar with the main components of the Xcode window:

- **Project navigator** — browse and select files in your project.
- **Editor area** — where you write and edit code.
- **Utilities (Inspector) area** — details about the selected item.
- **Debug area** — console output and debugging tools.
- **Toolbar** — build and run your app with the Play button.
- **Simulator** — a virtual iPhone/iPad for running your app without a physical device.

Practice navigating between different parts of the project using the Project navigator, then run the default app on the Simulator.

## Step 5: Write and run a basic Swift program (15 min)

1. Open the main Swift file (`ViewController.swift` for UIKit or `ContentView.swift` for SwiftUI).
2. Write a simple Swift program that prints to the console:

```swift
print("Hello, World!")
```

3. Look at the structure of a basic Swift program — how the file is organized and where your code runs.
4. Run the program using the Simulator and find your output in the **Debug area**.

Once you can build, run, and see "Hello, World!" in the console, your Mac is officially an iOS development machine.

## Knowledge check

1. What is Xcode?
   - [ ] A programming language made by Apple
   - [x] An integrated development environment (IDE) for building Apple-platform software
   - [ ] A virtual iPhone for testing apps
   - [ ] An app for designing icons
   > Xcode is Apple’s IDE for developing macOS, iOS, iPadOS, watchOS, and tvOS software. Swift is the language; the Simulator is the virtual device.

2. Which part of the Xcode window do you use to select which file to open?
   - [ ] The Toolbar
   - [ ] The Inspector
   - [x] The Navigator
   - [ ] The Debug area
   > The Navigator is where you move around your project and click a file to open it in the editor.

3. Where does the output of print("Hello, World!") appear when you run your app?
   - [ ] In the Simulator home screen
   - [x] In the Debug area console
   - [ ] In the Inspector
   - [ ] In the Mac App Store
   > Console output from print() shows up in Xcode’s Debug area when the program runs.

4. What is the Simulator used for?
   - [ ] Writing Swift code faster
   - [x] Running your app on a virtual iPhone or iPad without a physical device
   - [ ] Downloading Xcode components
   - [ ] Publishing apps to the App Store
   > The Simulator lets you run and test your app on virtual Apple devices right on your Mac.

