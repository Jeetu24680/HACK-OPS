import time
import re

def get_medicine_recommendations(symptoms):
    """
    Simulates a simple medicine recommendation system based on symptoms.
    This is for demonstration purposes only and does NOT provide real medical advice.
    """
    recommendations = {
        "fever": "Paracetamol, Ibuprofen",
        "headache": "Aspirin, Ibuprofen, Paracetamol",
        "cold": "Decongestants, cough syrup",
        "stomach_ache": "Antacids",
        "sore_throat": "Lozenges"
    }
    
    found_recommendations = []
    for symptom in symptoms:
        symptom_lower = symptom.lower().strip()
        if symptom_lower in recommendations:
            found_recommendations.append(
                f"For {symptom_lower}, we recommend: {recommendations[symptom_lower]}"
            )
    
    if found_recommendations:
        print("\n--- Medicine Recommendations ---")
        for rec in found_recommendations:
            print(f"- {rec}")
    else:
        print("\nNo specific medicine recommendations found for the symptoms provided.")

def find_nearby_places(place_type):
    """
    Simulates finding nearby medical shops or doctors with placeholder data.
    """
    places = {
        "medical shops": [
            {"name": "City Pharmacy", "number": "123-456-7890"},
            {"name": "Wellness Mart", "number": "123-456-7891"},
            {"name": "Health First", "number": "123-456-7892"}
        ],
        "doctors": [
            {"name": "Dr. Smith (General Physician)", "number": "123-456-7893"},
            {"name": "Dr. Jones (Pediatrician)", "number": "123-456-7894"},
            {"name": "Dr. Davis (Internal Medicine)", "number": "123-456-7895"}
        ]
    }
    
    print(f"\n--- Nearby {place_type.title()} ---")
    if place_type in places:
        for place in places[place_type]:
            print(f"- {place['name']}: {place['number']}")
    else:
        print(f"No nearby {place_type} information available.")

def set_appointment():
    """
    Simulates the process of setting an appointment.
    """
    doctors = ["Dr. Smith", "Dr. Jones", "Dr. Davis"]
    
    print("\n--- Set an Appointment ---")
    print("Available doctors:")
    for i, doctor in enumerate(doctors, 1):
        print(f"[{i}] {doctor}")
    
    try:
        choice = int(input("Enter the number of the doctor you would like to book an appointment with: "))
        if 1 <= choice <= len(doctors):
            selected_doctor = doctors[choice - 1]
            print(f"Booking appointment with {selected_doctor}...")
            time.sleep(2) # Simulate network delay
            print(f"Appointment with {selected_doctor} has been successfully scheduled!")
            print("A confirmation will be sent to your registered phone number.")
        else:
            print("Invalid choice. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():         # Main function to run all the programs
   
    print("Welcome to Rescue Net!")
    print("Rescue Net  is an AI-powered emergency lifeline that connects people to affordable medicines and immediate medical assistance, anytime and anywhere.")
    # print("Please note: This is a conceptual program. For real medical advice, always consult a professional.")
    
    symptoms_input = input("\nWhat are your symptoms? (e.g.--> fever, headache, cold): ")
    # symptoms_list = [symptom.strip() for symptom in symptoms_input.split(',') or symptoms_input.split()]
    # if symptoms_list == []:
    #     symptoms_list = [symptom.strip() for symptom in symptoms_input.split(' ')]
    
    symptoms_list = [symptom.strip() for symptom in re.split(r'[,\s]+', symptoms_input.strip()) if symptom]
    
    get_medicine_recommendations(symptoms_list)
    find_nearby_places("medical shops")
    
    while True:
        number_choice = input("Do you want the numbers of nearby doctors? (Yes/No): ").lower()
        if number_choice == 'yes':
            find_nearby_places("doctors")
            appointment_choice = input("\nWould you like to set an appointment with a doctor? (Yes/No): ").lower()
            if appointment_choice == 'yes':
                set_appointment()
            else:
                print("Thank you for using Rescue Net.")
            break
        elif number_choice == 'no':
            print("Thanks for using Rescue Net")        #We have to put a chat Bot
            break 
        else:
            print("Wrong choice")

    
    
if __name__ == "__main__":
    main()

