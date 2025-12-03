print("A.) Power = work/time")
print("B.) Energy = force * distance")
print("C.) Force = mass * acceleration")
print("D.) Pressure = force/area")
print("E.) Momentum = force * time")
i_am_ready = True
while i_am_ready:
    Formular = input("Which formular would you like to make use of?\n"
          "Type in the respective letter corresponding to the formular you want to choose: ").lower()
    if Formular == "a":
        formular = input("You chose to solve for Power,"
              " are you sure that is what you want to solve for?,"
              " type 'yes' or 'no': ").lower()
        if formular == "yes":
            work = float(input("Enter the work: "))
            time = float(input("Enter the time: "))
            power = work / time
            print(f"Power = {power}W ")
        else:
            print(f"{Formular}")
    elif Formular == "b":
        formular = input("You chose to solve for Energy,"
                         " are you sure that is what you want to solve for?,"
                         " type 'yes' or 'no': ").lower()
        if formular == "yes":
            force = float(input("Enter the force: "))
            distance = float(input("Enter the distance: "))
            energy = force * distance
            print(f"Energy = {energy}J ")
        else:
            print(f"{Formular}")
    elif Formular == "c":
        formular = input("You chose to solve for Force,"
                         " are you sure that is what you want to solve for?,"
                         " type 'yes' or 'no': ").lower()
        if formular == "yes":
            mass = float(input("Enter the mass: "))
            acceleration = float(input("Enter the acceleration: "))
            force = mass * acceleration
            print(f"Force = {force}N ")
        else:
            print(f"{Formular}")
    elif Formular == "d":
        formular = input("You chose to solve for Pressure,"
                         " are you sure that is what you want to solve for?,"
                         " type 'yes' or 'no': ").lower()
        if formular == "yes":
            force = float(input("Enter the force: "))
            area = float(input("Enter the area: "))
            pressure = force / area
            print(f"Pressure = {pressure}Nm-2")
        else:
            print(f"{Formular}")
    elif Formular == "e":
        formular = input("You chose to solve for Momentum,"
                         " are you sure that is what you want to solve for?,"
                         " type 'yes' or 'no': ").lower()
        if formular == "yes":
            force = float(input("Enter the force: "))
            time = float(input("Enter the time: "))
            momentum = force * time
            print(f"Momentum = {momentum}Ns ")
        else:
            print(f"{Formular}")