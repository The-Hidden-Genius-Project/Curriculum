# Top-Down Shooter Extension: Weapon Variety and Fire Styles

## Objectives

- **Create Multiple Weapon Types:** Geniuses will build different projectile types, each with its own behavior or visual style.
- **Expand Fire Mechanics:** Geniuses will learn how to structure their code to allow weapon switching and modular weapon logic.
- **Encourage Strategic Gameplay:** Geniuses will reflect on how different weapons support different playstyles (e.g., burst fire vs. spread shot).
- **Use Prefabs Creatively:** Geniuses will explore how prefab variations unlock new player abilities with minimal extra code.

## Overview

Geniuses will expand their shooting system by adding variety to their projectiles and weapon types. Rather than just firing one generic sphere, players will be able to fire rockets, spread shots, or slow heavy projectiles. Geniuses will modify the projectile system to work with different prefabs, set up basic weapon switching, and customize how different weapons behave. These systems are foundational in most action games, giving the player meaningful choices and personality in how they play.

## Required Materials

- A working **FireProjectile()** system from a previous lesson.
- A **Player GameObject** with existing firing capabilities.
- Multiple projectile prefabs (e.g., sphere, capsule, custom mesh, etc.).
- Unity Editor + Visual Studio.

---

## Step-by-Step Instructions

### Part 1: Create New Projectile Prefabs

video by it

1. Duplicate your existing projectile prefab in the **Project > Prefabs** folder.
2. Rename the copies:
   - `FastProjectile`
   - `SlowHeavyProjectile`
   - `SpreadProjectile`
3. Customize each one:
   - Change **Material/Color**.
   - Adjust **Rigidbody.mass**, **speed**, or **collider size**.
   - (Optional) Add a particle trail or sound effect to each prefab.

---

### Part 2: Set Up Weapon Switching

video by it

1. In your player shooting script (`PlayerShooting.cs` or similar), add an array of projectile prefabs:

```csharp
public GameObject[] projectilePrefabs;
private int currentWeaponIndex = 0;
```
2. Allow the player to switch weapons using a key press:
```csharp
void Update()
{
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
Part 3: Modify FireProjectile() to Use the Selected Weapon
1. Update your FireProjectile() method:
```csharp
void FireProjectile()
{
    if (Time.time - lastFireTime < projectileCooldown)
        return;

    lastFireTime = Time.time;

    Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
    Plane groundPlane = new Plane(Vector3.up, new Vector3(0, firePoint.position.y, 0));
    float distanceToPlane;

    if (groundPlane.Raycast(ray, out distanceToPlane))
    {
        Vector3 mouseWorldPos = ray.GetPoint(distanceToPlane);
        Vector3 direction = (mouseWorldPos - firePoint.position).normalized;

        GameObject selectedProjectile = projectilePrefabs[currentWeaponIndex];
        GameObject projectile = Instantiate(selectedProjectile, firePoint.position, Quaternion.LookRotation(direction));

        Rigidbody rb = projectile.GetComponent<Rigidbody>();
        if (rb != null)
        {
            rb.velocity = direction * projectileSpeed;
        }
    }
}
```
2. Assign different prefabs into the projectilePrefabs array in the Unity Inspector.
   
Part 4: Customize Each Projectile

1. Open each projectile prefab and create a new script for specialized behaviors if needed.

   i. Example: A rocket that moves slower but explodes on contact.

   ii. Example: A shotgun that fires multiple projectiles at once (use a loop in the FireProjectile logic).

2. Use tags or script names to identify them if needed.
   
Wrap-Up
Reflect:
Let Geniuses test each weapon and describe how it changes their approach. Encourage them to create a weapon that suits their own style or personality.

Discussion:
What makes a weapon “fun” or “satisfying” to use?
How does weapon variety affect level and enemy design?
What’s the difference between a powerful weapon and a balanced one?



```
