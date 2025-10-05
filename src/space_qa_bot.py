# Simple local QA script about Space & Planets

sample_context = """
The Solar System consists of various celestial bodies orbiting the Sun. 
Major planets include Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.
Each planet has different characteristics such as size, composition, atmosphere, and number of moons.
"""

def ask_question_local(question, context=sample_context):
    question_lower = question.lower()
    
    if "planets" in question_lower or "planet" in question_lower:
        return "The main planets in the Solar System are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune."
    elif "largest" in question_lower:
        return "Jupiter is the largest planet in the Solar System."
    elif "smallest" in question_lower:
        return "Mercury is the smallest planet in the Solar System."
    elif "earth" in question_lower:
        return "Earth is the third planet from the Sun and supports life."
    elif "mars" in question_lower:
        return "Mars is known as the Red Planet and has two moons: Phobos and Deimos."
    else:
        return "Sorry, I don't know the answer. Please ask another question about planets."

# Test run
if __name__ == "__main__":
    while True:
        q = input("Question: ")
        if q.lower() in ["exit", "quit"]:
            print("Exiting...")
            break
        print("Answer:", ask_question_local(q))
