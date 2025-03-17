# **C# Syntax Cheat Sheet for Unity Beginners**  

## **1. Basic Structure**
```csharp
using System; // Importing libraries

class Program
{
    static void Main() // Entry point of the program
    {
        Console.WriteLine("Hello, World!"); // Prints to the console
    }
}
```

## **2. Variables & Data Types**
```csharp
int age = 15;          // Integer
float speed = 4.5f;    // Floating point number (requires 'f' suffix)
double price = 19.99;  // Double precision floating point
char letter = 'A';     // Single character (use single quotes)
string name = "Genius"; // Text (use double quotes)
bool isRunning = true; // Boolean (true/false)
```

## **3. Comments**
```csharp
// This is a single-line comment

/* 
   This is a 
   multi-line comment 
*/
```

## **4. Operators**
```csharp
int x = 10, y = 5;

int sum = x + y;  // Addition (+)
int diff = x - y; // Subtraction (-)
int prod = x * y; // Multiplication (*)
int quot = x / y; // Division (/)
int rem = x % y;  // Modulus (%)

// Comparison Operators
bool isEqual = (x == y); // Equal to
bool isNotEqual = (x != y); // Not equal to
bool isGreater = (x > y); // Greater than
bool isLess = (x < y); // Less than

// Logical Operators
bool andOp = (x > 5 && y < 10); // AND (both true)
bool orOp = (x > 5 || y > 10);  // OR (at least one true)
bool notOp = !(x > y);          // NOT (inverts true/false)
```

## **5. Conditionals**
```csharp
int score = 85;

if (score >= 90)
{
    Console.WriteLine("You got an A!");
}
else if (score >= 80)
{
    Console.WriteLine("You got a B!");
}
else
{
    Console.WriteLine("You need to study more.");
}
```

## **6. Loops**
```csharp
// For Loop
for (int i = 0; i < 5; i++)
{
    Console.WriteLine("Loop iteration: " + i);
}

// While Loop
int count = 0;
while (count < 5)
{
    Console.WriteLine("Count: " + count);
    count++;
}

// Do-While Loop (runs at least once)
int num = 0;
do
{
    Console.WriteLine("Number: " + num);
    num++;
} while (num < 5);
```

## **7. Arrays**
```csharp
int[] numbers = {1, 2, 3, 4, 5}; // Array of integers
Console.WriteLine(numbers[0]); // Access first element (index 0)
numbers[2] = 10; // Change value at index 2
```

## **8. Lists (More Flexible than Arrays)**
```csharp
using System.Collections.Generic;

List<string> fruits = new List<string>() { "Apple", "Banana", "Cherry" };
fruits.Add("Mango"); // Add an item
fruits.Remove("Banana"); // Remove an item
Console.WriteLine(fruits.Count); // Get number of elements
```

## **9. Functions (Methods)**
```csharp
void SayHello()
{
    Console.WriteLine("Hello, Genius!");
}

SayHello(); // Call the function

// Function with Parameters
int AddNumbers(int a, int b)
{
    return a + b;
}

int result = AddNumbers(5, 3);
Console.WriteLine(result); // Output: 8
```

## **10. Classes & Objects**
```csharp
class Player
{
    public string name;
    public int health;

    public void Introduce()
    {
        Console.WriteLine("Hi, I'm " + name + " with " + health + " health.");
    }
}

Player player1 = new Player();
player1.name = "Hero";
player1.health = 100;
player1.Introduce(); // Output: Hi, I'm Hero with 100 health.
```

## **11. Unity-Specific Basics**
```csharp
using UnityEngine; // Required for Unity scripts

public class PlayerController : MonoBehaviour
{
    void Start() // Runs once at the beginning
    {
        Debug.Log("Game Started!");
    }

    void Update() // Runs every frame
    {
        if (Input.GetKeyDown(KeyCode.Space)) // Detect Spacebar press
        {
            Debug.Log("Jump!");
        }
    }
}
```
