#REAL TIME HEALTH CHECK DASHBOARD CLI VERSION


def calculate_bmi(weight_kg, height_cm):
    height_m = height_cm/100
    return round(weight_kg/(height_m **2), 2)

def analyze_temp(temp_c):
    if temp_c <35:
        return "Warning!! Hypothermia Risk!"
    elif temp_c >38:
        return "Fever Detected"
    else:
        return "Temperature is normal"

def analyze_pulse(pulse):
    if pulse<60:
        return " Low heart rate (bradycardia)"
    elif pulse>100:
        return " High heart rate (tachycardia)"
    else:
        return"Normal heart rate"

def water_recommendation(weight_kg):
    water_liters= round (weight_kg * 0.33, 2)
    return f"Recommended daily water intake : {water_liters}L"

def health_check():
    while True:
        print("\n Welcome to the Real Time Health Dashboard \n")

        name= input("Enter your name : ")
        age=int( input("Enter your age : "))
        weight=int( input("Enter your weight(kg) : "))
        height=int( input("Enter your height(cm) : "))
        temp=int( input("Enter your body temperature : "))
        pulse=int( input("Enter your heart rate(bpm) : "))

        print(f"\n Analyzing data for {name} .........")

        bmi= calculate_bmi(weight, height)
        temp_analysis= analyze_temp(temp)
        pulse= analyze_pulse(pulse)
        water= water_recommendation(weight)


        print("\n=== Health Summary ===")
        print(f"BMI: {bmi}")
        if bmi < 18.5:
             print("Underweight")

        elif bmi>25:
            print("Overweight")

        else:
            print("BMI is in healthy range")

        print(temp_analysis)
        print(pulse)
        print(water)
        print("\nStay Healthy, Stay Hydrated!")

        again=input("\nWould you like to check another person(y/n): ").lower()
        if again != "y":
            print("Exiting Health dashboard. Take care!!")
            break

if __name__ =="__main__":
    health_check()
