# Top-Down Shooter Extension: Firing Projectiles

## Objectives

- **Adding Projectiles to Game:** Geniuses will learn to simulate projectiles in Unity 6 using scripts in C# and the Unity Editor. 
- **Adding Button Commands to Game:** Geniuses will learn to create their own button commands for projectiles and additional ones for their game. 
- **Design Flexibility:** Set the stage for further game extensions (e.g., adding shooting or more game modes).

## Overview

- Geniuses will be implementing two new functions to their project: RotateToMouse() and FireProjectile(). This will allow the player object to fire projectiles in the direction their mouse is located. Geniuses will also be introduced to a adding button command to enable to player to fire a projectile when a key on the keyboard is pressed.

## Required Materials

- The **Roll‑A‑Ball** Unity project (completed from the previous unit).
- Familiarity with the Unity Editor, C# basics, and the existing Ball Movement script.
- Visual Studio (or your preferred code editor for Unity).

---

## Step-by-Step Instructions



Part 1: 

  https://github.com/user-attachments/assets/ce743801-e631-442e-a752-ce5ca8889f6b
  
  1. Create a new sphere GameObject and name it "Projectile".
  
  2. Reset the GameObject in the Inspector (this sets the object to the origin of the Scene).
  
  3. Add a RigidBody Component to the Projectile GameObject (Not RigidBody 2D).
  
  4. Add a Box Collider.
  
  5. Make the projectile prefab by dragging it into your "Prefabs" folder so it becomes a reusable object.
  
  6. Delete the "Projectle" GameObject from the hierarchy.

Part 2:

video:

1. Add the following import at the top of the `PlayerController.cs` script:
   
```csharp
using System.Collections
```
2. Add the following variables to the `PlayerController.cs` script:
```csharp
public GameObject projectilePrefab;
public float projectileSpeed;
public Transform firePoint;
public float projectileCooldown;
```
3. Create an empty object named `firePoint`.
4. Drag the firePoint object into the Player GameObject. This will make firePoint a **child** object of player, which will allow it to move with the player. 

5. Position the firePoint object just a little bit in front of your Player GameObject, so the object doesn't touch the player. You may need to edit the player's box collider component so that it is not touching the firePoint.

6. In the Unity Editor, drag the Projectile prefab into the projectilePrefab and firePoint object into their respective slots of the  PlayerController script in the Inspector. 
video:
7. Add 2 new functions to `PlayerController.cs`: 

  ```csharp
  void RotateTowardsMouse()
  {
    // Step 1: Ray from the camera, through the mouse
    Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
    
    // Step 2: Create a plane at the player’s Y level (XZ plane)
    Plane groundPlane = new Plane(Vector3.up, new Vector3(0, transform.position.y, 0));
    float distanceToPlane;
    
    // Step 3: See where the ray intersects the plane
    if (groundPlane.Raycast(ray, out distanceToPlane))
    {
      // Step 4: Get that point in world space
      Vector3 mouseWorldPosition = ray.GetPoint(distanceToPlane);
      
      // Step 5: Calculate direction from *player* to *that point*
      Vector3 direction = (mouseWorldPosition - transform.position).normalized;
      
      // Step 6: Face the player that way (only rotate on Y)
      Quaternion targetRotation = Quaternion.LookRotation(direction);
      transform.rotation = Quaternion.Euler(0f, targetRotation.eulerAngles.y, 0f);
  }
  //this will set a timer for the projectile so the player cannot spam it. the time can be changed with projectileCooldown
  IEnumerator FireCooldown()
    {
        canFire = false;

        FireProjectile();

        yield return new WaitForSeconds(projectileCooldown); //duration until next projectile can fire

        canFire = true;
    }

    // Fires a projectile in the direction of the mouse pointer
  void FireProjectile()
  {
    // Creates a ray from the camera to the mouse position
    Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);

    // Defines a flat horizontal plane at the height of the fire point (where the projectile starts)
    Plane groundPlane = new Plane(Vector3.up, new Vector3(0, firePoint.position.y, 0));

    // Holds the distance from the camera to where the ray hits the ground plane
    float distanceToPlane;

    // Checks if the ray actually hits the ground plane
    if (groundPlane.Raycast(ray, out distanceToPlane))
    {
        // Calculates the point on the plane where the mouse is aiming
        Vector3 target = ray.GetPoint(distanceToPlane);

        // Gets the direction from the fire point to the target point, normalized to a unit vector
        Vector3 direction = (target - firePoint.position).normalized;

        // Spawns a projectile at the fire point, facing the target direction
        GameObject projectile = Instantiate(projectilePrefab, firePoint.position, Quaternion.LookRotation(direction));

        // Grabs the Rigidbody component of the projectile (so we can apply physics)
        Rigidbody rb = projectile.GetComponent<Rigidbody>();

        // If the projectile has a Rigidbody, apply force to shoot it in the target direction
        if (rb != null)
        {
            rb.AddForce(direction * projectileSpeed, ForceMode.VelocityChange);
        }
      }
    }
}
  ```
  6. Inside the Update() or FixedUpdate() function of `PlayerController.cs`, add the following code. This tells our player to fire a projectile whenever the "space" key is pressed, and rotates our aim towards where our mouse is:
     
     ```csharp
      if (Input.GetKeyDown(KeyCode.Space) && canFire)
        {
            StartCoroutine(FireCooldown());
        }

        RotateTowardsMouse(); 
     ```
  8. Create a new script named "Projectile".
  
  9. Add the following code:
     
     ```csharp
             using UnityEngine;
             
             public class Projectile : MonoBehaviour
             {
               public float lifeTime = 3f;
             
             void Start()
             {
               Destroy(gameObject, lifeTime); // Destroy the projectile after 3 seconds
             }
             }
     ```

You will need to assign all values in the inspector with their respective objects or inputs, or your script **will not work**. Be sure to check for spelling errors and scope problems if any issues arise. Check your console to make sure there are no errors. 

8. Test your game out. Observe that whatever direction your mouse is pointing, the projectile fires. If this is not working, look at the console and check for errors. Check the script for correct spelling, as well.


## Wrap-Up

- **Reflect:**  
This is quite a hefty script with a lot of questions that may be asked by Geniuses. Ask Geniuses how they feel about the material and slowly go over what each line of code is doing.

- **Discussion:**  
How does having ranged attacks versus melee attacks change the flow of the game?
What is a prefab?
Why do we use prefabs?



