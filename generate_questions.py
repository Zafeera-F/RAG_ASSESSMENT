"""
Generate 50 evaluation questions based on aviation documents.

This script helps create the required question set:
- 20 simple factual questions
- 20 applied questions (scenario-based)
- 10 higher-order reasoning questions
"""
import json
from pathlib import Path


# Customized questions based on ATPL Instrumentation PDF

SAMPLE_QUESTIONS = {
    "simple_factual": [
        "What is the definition of static pressure?",
        "What is dynamic pressure in aviation?",
        "What is pitot pressure?",
        "What instruments use static pressure only?",
        "What instruments use both pitot and static pressure?",
        "What is the purpose of a pitot tube?",
        "What is position error in a pitot-static system?",
        "What is manoeuvre-induced error?",
        "What are the advantages of static vents?",
        "What is the function of a pitot heater?",
        "What is indicated airspeed (IAS)?",
        "What is true airspeed (TAS)?",
        "What is Mach number?",
        "What is the purpose of an Air Data Computer (ADC)?",
        "What is the definition of terrestrial magnetism?",
        "What is gyroscopic precession?",
        "What is rigidity in space?",
        "What is the purpose of an artificial horizon?",
        "What is the function of a turn coordinator?",
        "What is a Flight Management System (FMS)?",
        "What is EFIS in aviation?",
        "What is a radio altimeter?",
        "What is GPWS?",
        "What is ACAS/TCAS?",
        "What is a Flight Data Recorder (FDR)?",
        "What is a Cockpit Voice Recorder (CVR)?",
        "What is Total Air Temperature (TAT)?",
        "What is density altitude?",
        "What is ram rise?",
        "What is the purpose of an autopilot system?"
    ],

    "applied_scenario": [
        "What should a pilot do if the pitot tube becomes blocked during flight?",
        "How would an altimeter behave if the static port becomes blocked?",
        "What indications would appear if both pitot and static sources failed?",
        "How should a pilot respond to unreliable airspeed indications?",
        "What actions should be taken if icing forms on the pitot probe?",
        "How should a pilot use the alternate static source system?",
        "How can manoeuvre-induced error affect instrument readings during climb?",
        "What checks should be performed on the pitot-static system before flight?",
        "How should a pilot respond to gyro instrument failure in IFR conditions?",
        "What procedure should be followed if the vacuum system fails?",
        "How can cross-checking instruments help detect instrument failure?",
        "What should a pilot do if the directional gyro drifts excessively?",
        "How should a pilot interpret GPWS warnings during approach?",
        "What actions are required after a TCAS resolution advisory?",
        "How should a pilot respond to a stall warning indication?",
        "What should be done if the air temperature probe gives abnormal readings?",
        "How can a pilot identify static source blockage symptoms?",
        "What is the correct response to an autopilot malfunction?",
        "How should a pilot manage flight using standby instruments only?",
        "How do electronic flight displays improve situational awareness?"
    ],

    "higher_order_reasoning": [
        "Compare analogue cockpit instruments with glass cockpit displays.",
        "Analyze the relationship between temperature, air density, and aircraft performance.",
        "Explain how pressure errors affect pitot-static instrument accuracy.",
        "Compare the advantages and limitations of mechanical and electronic flight instruments.",
        "Why are gyroscopic instruments essential for IFR flying?",
        "How does turbulence affect static pressure measurement?",
        "Evaluate the importance of redundancy in aircraft instrumentation systems.",
        "Explain the aerodynamic and operational effects of unreliable airspeed indications.",
        "How do Air Data Computers improve flight safety and accuracy?",
        "Analyze the advantages of EFIS over conventional instrument panels.",
        "Explain how Mach number limitations affect high-altitude flight operations.",
        "Compare INS and IRS navigation systems.",
        "How do warning systems like GPWS and TCAS reduce accident risk?",
        "Evaluate the impact of instrument failure on pilot workload during emergencies.",
        "Explain the relationship between temperature measurement and aircraft performance calculations.",
        "Why is accurate altitude measurement critical during instrument approaches?",
        "Analyze the causes and effects of gyro drift errors.",
        "How do autopilot and flight director systems improve flight efficiency?",
        "Explain the operational significance of manoeuvre-induced error during go-arounds.",
        "How do modern electronic instrumentation systems improve aviation safety?"
    ]
}


def generate_question_file(output_path: str = "evaluation/questions.json"):
    """Generate a JSON file with all 50 questions."""
    
    questions = {
        "simple_factual": SAMPLE_QUESTIONS["simple_factual"][:20],
        "applied_scenario": SAMPLE_QUESTIONS["applied_scenario"][:20],
        "higher_order_reasoning": SAMPLE_QUESTIONS["higher_order_reasoning"][:10]
    }
    
    # Flatten into single list with metadata
    all_questions = []
    
    for category, qs in questions.items():
        for i, q in enumerate(qs, 1):
            all_questions.append({
                "id": len(all_questions) + 1,
                "category": category,
                "question": q
            })
    
    # Save to file
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(all_questions, f, indent=2)
    
    print(f"Generated {len(all_questions)} questions")
    print(f"Saved to: {output_path}")
    print(f"\nBreakdown:")
    print(f"  Simple factual: {len(questions['simple_factual'])}")
    print(f"  Applied scenario: {len(questions['applied_scenario'])}")
    print(f"  Higher-order reasoning: {len(questions['higher_order_reasoning'])}")
    
    return all_questions


if __name__ == "__main__":
    questions = generate_question_file()
    
    print("\n" + "="*60)
    print("IMPORTANT: Customize these questions based on your documents!")
    print("="*60)
    print("\nEdit this file to replace sample questions with ones")
    print("specific to the aviation documents you're working with.")