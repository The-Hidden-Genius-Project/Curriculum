# Top-Down Shooter Extension: Weapon Variety and Fire Styles

## Objectives

- **Create Multiple Weapon Types:** Geniuses will build different projectile types, each with its own behavior or visual style.
- **Expand Fire Mechanics:** Geniuses will learn how to structure their code to allow weapon switching and modular weapon logic.
- **Encourage Strategic Gameplay:** Geniuses will reflect on how different weapons support different playstyles (e.g., burst fire vs. spread shot).
- **Use Prefabs Creatively:** Geniuses will explore how prefab variations unlock new player abilities with minimal extra code.

## Overview

Geniuses will expand their shooting system by adding variety to their projectiles and weapon types. Rather than just firing one generic sphere, players will be able to fire rockets, spread shots, or slow heavy projectiles. Geniuses will modify the projectile system to work with different prefabs, set up basic weapon switching, and customize how different weapons behave. These systems are foundational in most action games, giving the player meaningful choices and personality in how they play.

## Required Materials

- A working **FireProjectile()** function from the **Firing Projectiles - Week 3** lesson or another.
- A **Player GameObject** with existing firing capabilities.
- Multiple projectile prefabs (e.g., sphere, capsule, custom mesh, etc.).
- Unity 6 Editor + Visual Studio.

---

## Step-by-Step Instructions

### Part 1: Create New Projectile Prefabs

video by it

1. Duplicate your existing projectile prefab in the **Project > Prefabs** folder.
2. Rename the copies:
   - `FastProjectile`
   - `SlowHeavyProjectile`
   - `SpreadProjectile`
3. Customize each one by dragging them into the Scene. After you have modified them, you will need to drag them back into the Prefabs folder and click "Original Prefab" when the window appears. (MAKE SURE YOU ARE IN THE PREFAB EDITING WINDOW OR CHANGES WILL NOT BE SAVED TO ALL PREFABS):
   - Change **Material/Color**.
   - Adjust **Rigidbody.mass**, **speed**, or **collider size**.
   - Adjust the speed variable for each one
   - (Optional) Add a particle trail or sound effect to each prefab.

---

### Part 2: Set Up Weapon Switching

video by it

1. In your player shooting script (`PlayerShooting.cs` or similar), add the following variables:

```csharp
//THIS IS AN ARRAY. It will replace your current projectilePrefab variable
public GameObject[] projectilePrefabs;
private int currentWeaponIndex = 0;
```
2. Allow the player to switch weapons using a key press:
```csharp
void Update()
{
    //press Q to switch weapons
    if (Input.GetKeyDown(KeyCode.Q))
    {
        currentWeaponIndex = (currentWeaponIndex + 1) % projectilePrefabs.Length;
    }
    
    if (Input.GetKeyDown(KeyCode.Space))
    {
        FireProjectile();
    }
}

```
### Part 3: Modify FireProjectile() to Use the Selected Weapon
1. Update your FireProjectile() method (You can copy and paste this over the FireProjectile() function to make it simpler):
```csharp
 void FireProjectile()
    {
        Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
        Plane groundPlane = new Plane(Vector3.up, new Vector3(0, firePoint.position.y, 0));
        float distanceToPlane;

        if (groundPlane.Raycast(ray, out distanceToPlane))
        {
            Vector3 target = ray.GetPoint(distanceToPlane);
            Vector3 direction = (target - firePoint.position).normalized;

            //Replace your code with the following
            GameObject selectedProjectile = projectilePrefabs[currentWeaponIndex];

            // NEW: If using a shotgun/spread weapon (e.g., index 1), fire in a cone
            if (currentWeaponIndex == 1)
            {
                int numberOfProjectiles = 5; // bullets in spread
                float spreadAngle = 45f;     // total spread angle

                Quaternion baseRotation = Quaternion.LookRotation(direction);
                float halfAngle = spreadAngle / 2f;

                for (int i = 0; i < numberOfProjectiles; i++)
                {
                    // Spread angle based on index
                    float angleOffset = Mathf.Lerp(-halfAngle, halfAngle, i / (numberOfProjectiles - 1f));

                    // Rotate direction around Y axis
                    Quaternion rotation = baseRotation * Quaternion.Euler(0, angleOffset, 0);
                    Vector3 spreadDirection = rotation * Vector3.forward;

                    GameObject spreadProjectile = Instantiate(selectedProjectile, firePoint.position, rotation);

                    Rigidbody rb = spreadProjectile.GetComponent<Rigidbody>();
                    if (rb != null)
                    {
                        rb.AddForce(spreadDirection * projectileSpeed, ForceMode.VelocityChange);
                    }
                }
            }
            else
            {
                //  DEFAULT: Regular single projectile
                GameObject projectile = Instantiate(selectedProjectile, firePoint.position, Quaternion.LookRotation(direction));

                Rigidbody rb = projectile.GetComponent<Rigidbody>();
                if (rb != null)
                {
                    rb.AddForce(direction * projectileSpeed, ForceMode.VelocityChange);
                }
            }
        }
    }

```
2. Assign your different prefabs into the projectilePrefabs array in the Unity Inspector. This can be done by:
   
   i.  Clicking on `Player` in the hierarchy.
   ii. Go to the `PlayerController.cs` component
   iii. Click on "projectilePrefabs" and press the "+" button.
   iv. For each projectile prefab you have (currently 2), drag them into the slots from your "Prefabs" folder.

4. Test your game out. Your initial weapon should be a singular object shot out. When you press Q, it should switch to a spreadshot. If there are any problems, review the script and check your console for errors.
5. Geniuses may have other ideas for weapons. Allow them to experiment and try out new code and combination to make variations. 
   
### Wrap-Up
-**Reflect:**
Let Geniuses test each weapon and describe how it changes their approach. Encourage them to create a weapon that suits their own style or personality.

-**Discussion:**
What makes a weapon “fun” or “satisfying” to use?
How does weapon variety affect level and enemy design?
What’s the difference between a powerful weapon and a balanced one?



```
