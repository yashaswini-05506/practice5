def calculate_bmi(weight_str, height_str):
    # Convert string inputs to float
    weight = float(weight_str)
    height = float(height_str)

    # Calculate BMI using the formula: BMI = weight / (height * height)
    bmi = weight / (height * height)

    # Display the result
    print(f"Weight: {weight} kg")
    print(f"Height: {height} m")
    print(f"Your BMI is: {bmi:.2f}")
