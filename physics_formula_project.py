import math

# Physics formulas
# 1. Speed: v = d / t
# 2. Force: F = m * a
# 3. Kinetic Energy: KE = 0.5 * m * v**2
# 4. Ohm's Law: V = I * R
# 5. Gravitational Potential Energy: PE = m * g * h

def speed(distance, time):
    return distance / time


def force(mass, acceleration):
    return mass * acceleration


def kinetic_energy(mass, velocity):
    return 0.5 * mass * velocity ** 2


def ohms_law(current, resistance):
    return current * resistance


def potential_energy(mass, height, g=9.8):
    return mass * g * height


def main():
    while True:
        print("\nPHYSICS FORMULA CALCULATOR")
        print("1. Speed (v = d / t)")
        print("2. Force (F = m * a)")
        print("3. Kinetic Energy (KE = 1/2 m v^2)")
        print("4. Ohm's Law (V = I * R)")
        print("5. Potential Energy (PE = mgh)")
        print("6. Exit")

        choice = input("Select a formula (1-6): ")

        if choice == "1":
            d = float(input("Enter distance (m): "))
            t = float(input("Enter time (s): "))
            print("Speed =", speed(d, t), "m/s")

        elif choice == "2":
            m = float(input("Enter mass (kg): "))
            a = float(input("Enter acceleration (m/s^2): "))
            print("Force =", force(m, a), "N")

        elif choice == "3":
            m = float(input("Enter mass (kg): "))
            v = float(input("Enter velocity (m/s): "))
            print("Kinetic Energy =", kinetic_energy(m, v), "J")

        elif choice == "4":
            I = float(input("Enter current (A): "))
            R = float(input("Enter resistance (Ω): "))
            print("Voltage =", ohms_law(I, R), "V")

        elif choice == "5":
            m = float(input("Enter mass (kg): "))
            h = float(input("Enter height (m): "))
            print("Potential Energy =", potential_energy(m, h), "J")

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
