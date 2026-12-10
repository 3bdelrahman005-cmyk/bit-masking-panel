"""
BMG Project 3
Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler
Bit Maskeleme Paneli / Sanal Donanım Durum Paneli

Student number: 25360859427
"""

FEATURES = [
    "CPU", "RAM", "Disk", "GPU",
    "Network", "Keyboard", "Mouse", "Display"
]

status_register = 0  # 8-bit Flags / Status Register


def make_mask(bit_index):
    """Create a mask with only the selected bit set to 1."""
    return 1 << bit_index


def show_status():
    """Display the 8-bit register and the state of all virtual components."""
    binary_value = format(status_register, "08b")
    print("\n" + "=" * 52)
    print("       VIRTUAL HARDWARE STATUS REGISTER")
    print("=" * 52)
    print(f"Register (Binary): {binary_value}")
    print(f"Register (Hex)   : 0x{status_register:02X}")
    print(f"Register (Decimal): {status_register}")
    print("-" * 52)

    for index, feature in enumerate(FEATURES):
        mask = make_mask(index)
        state = "ON" if (status_register & mask) != 0 else "OFF"
        print(f"Bit {index} | {feature:<10} | {state}")
    print("=" * 52)


def select_feature():
    """Ask the user to select one of the eight virtual components."""
    print("\nSelect a component:")
    for index, feature in enumerate(FEATURES):
        print(f"{index}: {feature}")

    while True:
        try:
            index = int(input("Enter bit number (0-7): "))
            if 0 <= index <= 7:
                return index
            print("Please enter a number between 0 and 7.")
        except ValueError:
            print("Invalid input. Please enter an integer.")


def enable_feature():
    """OR: set the selected bit to 1."""
    global status_register
    index = select_feature()
    mask = make_mask(index)
    status_register |= mask
    print(f"{FEATURES[index]} enabled using OR operation.")


def disable_feature():
    """AND with NOT mask: set the selected bit to 0."""
    global status_register
    index = select_feature()
    mask = make_mask(index)
    status_register &= ~mask
    status_register &= 0xFF
    print(f"{FEATURES[index]} disabled using AND + NOT operations.")


def toggle_feature():
    """XOR: invert the selected bit."""
    global status_register
    index = select_feature()
    mask = make_mask(index)
    status_register ^= mask
    print(f"{FEATURES[index]} state toggled using XOR operation.")


def check_feature():
    """AND: check whether the selected bit is 1 or 0."""
    index = select_feature()
    mask = make_mask(index)
    if status_register & mask:
        print(f"{FEATURES[index]} is ON.")
    else:
        print(f"{FEATURES[index]} is OFF.")


def invert_register():
    """NOT: invert all eight bits."""
    global status_register
    status_register = (~status_register) & 0xFF
    print("All register bits inverted using NOT operation.")


def shift_left():
    """Shift all bits one position to the left, keeping 8 bits."""
    global status_register
    status_register = (status_register << 1) & 0xFF
    print("Register shifted left by one position.")


def shift_right():
    """Shift all bits one position to the right."""
    global status_register
    status_register = status_register >> 1
    print("Register shifted right by one position.")


def reset_register():
    """Clear all eight status bits."""
    global status_register
    status_register = 0
    print("All components have been turned OFF. Register reset.")


def print_menu():
    print("\n========== BIT MASKING CONTROL PANEL ==========")
    print("1. Enable a component       (OR)")
    print("2. Disable a component      (AND + NOT)")
    print("3. Toggle a component       (XOR)")
    print("4. Check a component        (AND)")
    print("5. Invert all bits          (NOT)")
    print("6. Shift Left")
    print("7. Shift Right")
    print("8. Reset the register")
    print("0. Exit")
    print("===============================================")


def main():
    print("BMG - Project 3: Bit Masking Panel")
    print("8-bit virtual hardware status simulation.")
    show_status()

    actions = {
        "1": enable_feature,
        "2": disable_feature,
        "3": toggle_feature,
        "4": check_feature,
        "5": invert_register,
        "6": shift_left,
        "7": shift_right,
        "8": reset_register,
    }

    while True:
        print_menu()
        choice = input("Your choice: ").strip()

        if choice == "0":
            print("Program finished. Thank you!")
            break

        action = actions.get(choice)
        if action is None:
            print("Invalid menu choice. Please select 0-8.")
            continue

        action()
        # The register and all eight component states are shown after
        # every successful operation.
        show_status()


if __name__ == "__main__":
    main()
