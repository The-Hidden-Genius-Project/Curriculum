# Top-Down Shooter Extension: Weapon Variety, Weapon Adjustments

## Objectives

- **Add Weapon Firing Cooldowns:** Geniuses will learn to implement a timer that limits how often a weapon can fire.
- **Support Weapon Variety:** Geniuses will structure their script to allow multiple weapons to have different rates of fire.
- **Build Configurable Weapons:** Geniuses will set up public variables in the script to easily change fire speed, prefab, and damage per weapon.
- **Balance Gameplay Through Code:** Geniuses will understand how scripting rate of fire directly affects the pacing and strategy of their top-down shooter.

## Overview

Geniuses will expand their shooting system to support multiple types of weapons with different fire rates. Instead of letting the player spam fire, a cooldown system will be introduced, making each shot feel more deliberate and allowing for strategic variety between weapons. These changes will lay the foundation for slow, powerful weapons like rocket launchers or fast, low-damage weapons like SMGs. By exposing variables in the Unity Inspector, Geniuses will also learn how to tune and test different weapon values quickly.

## Required Materials

- A working top-down shooter project with player movement and a FireProjectile script.
- Unity Editor and Visual Studio or other C# code editor.
- Familiarity with prefabs, Update(), and basic Unity input systems.

---

## Step-by-Step Instructions

### Part 1: Add Firing Cooldown Logic

video by it

1. Open your existing `FireProjectile()` function in the `PlayerController.cs` (or related weapon script).
2. At the top of your script, add the following variables:

```csharp
public GameObject projectilePrefab;
public Transform firePoint;
public float projectileSpeed = 10f;
public float fireCooldown = 0.5f;
private float lastFireTime = 0f;
```
3. Modify your Update() function to include a cooldown check:

```csharp
void Update()
{
    if (Input.GetKeyDown(KeyCode.Space) && Time.time - lastFireTime >= fireCooldown)
    {
        FireProjectile();
        lastFireTime = Time.time;
    }

    RotateTowardsMouse();
}
```
4. Your FireProjectile() function can remain the same as before:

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

        GameObject projectile = Instantiate(projectilePrefab, firePoint.position, Quaternion.LookRotation(direction));
        Rigidbody rb = projectile.GetComponent<Rigidbody>();

        if (rb != null)
        {
            rb.velocity = direction * projectileSpeed;
        }
    }
}
```

### Part 2: Adjust Weapons via Inspector

video

1. With your player selected in the Hierarchy, look at the PlayerController script component in the Inspector.

  You should see these adjustable fields:

    i. Projectile Speed

    ii. Fire Cooldown

    iii. Projectile Prefab

2. Now you can create different “weapon behaviors” just by tweaking the values:

  i. Laser Gun: fireCooldown = 0.2f, projectileSpeed = 30f

  ii. Pistol: fireCooldown = 0.5f, projectileSpeed = 20f

  iii. Rocket: fireCooldown = 1.5f, projectileSpeed = 10f

### Part 3: Optional – Use Different Prefabs Per Weapon

video

1. Create additional projectile prefabs (with different size, speed, or color).

2. Duplicate your PlayerController script or extract the firing logic into a new script called WeaponFire.cs.

3. Attach different firing scripts or weapon prefabs to the player or weapons you design later.

### Part 4: Testing Your Fire Rates

video

1. Press Play in Unity.

2. Hold or tap Spacebar.

3. Observe:

  i. Does the fire rate feel right?

  ii. Does it feel overpowered or too slow?

  iii. How would this affect a wave of enemies?

4. Tweak the fireCooldown and projectileSpeed values in the Inspector until the feel matches the weapon style.

### Wrap-Up

- **Reflect:**  
Ask Geniuses what kinds of weapons they imagine adding next. Did slowing down the fire rate make the weapon feel more powerful? Less chaotic?

- **Discussion:**
What’s the gameplay difference between fast and slow weapons?
How does cooldown affect player behavior and rhythm?
Why do we expose these values in the Inspector instead of hardcoding them?