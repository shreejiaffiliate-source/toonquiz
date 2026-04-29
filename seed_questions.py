import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from toon_quiz.models import Question

def seed_data():
    kids_questions = [
        # --- KIDS MODE (100 UNIQUE QUESTIONS - NO REPEATS) ---
        
        # CATEGORY: ALPHABET
        {"text": "What comes after A?", "option_a": "B", "option_b": "C", "option_c": "D", "option_d": "E", "correct_option": "A", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before C?", "option_a": "D", "option_b": "B", "option_c": "A", "option_d": "E", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after E?", "option_a": "D", "option_b": "G", "option_c": "F", "option_d": "H", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What is the first letter of the alphabet?", "option_a": "Z", "option_b": "B", "option_c": "C", "option_d": "A", "correct_option": "D", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What is the last letter of the alphabet?", "option_a": "A", "option_b": "X", "option_c": "Z", "option_d": "Y", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after P?", "option_a": "O", "option_b": "Q", "option_c": "R", "option_d": "S", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before M?", "option_a": "K", "option_b": "L", "option_c": "N", "option_d": "O", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after S?", "option_a": "T", "option_b": "R", "option_c": "U", "option_d": "V", "correct_option": "A", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before H?", "option_a": "I", "option_b": "F", "option_c": "G", "option_d": "J", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What letter comes after K?", "option_a": "J", "option_b": "L", "option_c": "M", "option_d": "N", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What letter comes before X?", "option_a": "Y", "option_b": "Z", "option_c": "W", "option_d": "V", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after U?", "option_a": "T", "option_b": "W", "option_c": "V", "option_d": "X", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before R?", "option_a": "Q", "option_b": "S", "option_c": "P", "option_d": "T", "correct_option": "A", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "Which letter starts the word 'Apple'?", "option_a": "B", "option_b": "C", "option_c": "A", "option_d": "D", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "Which letter starts the word 'Dog'?", "option_a": "B", "option_b": "D", "option_c": "C", "option_d": "E", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after G?", "option_a": "F", "option_b": "I", "option_c": "H", "option_d": "J", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before J?", "option_a": "I", "option_b": "K", "option_c": "H", "option_d": "L", "correct_option": "A", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes after W?", "option_a": "V", "option_b": "X", "option_c": "Y", "option_d": "Z", "correct_option": "B", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What comes before D?", "option_a": "E", "option_b": "B", "option_c": "C", "option_d": "F", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},
        {"text": "What letter starts the word 'Zebra'?", "option_a": "X", "option_b": "Y", "option_c": "Z", "option_d": "W", "correct_option": "C", "difficulty": "KIDS", "category": "Alphabet"},

        # CATEGORY: MATH & NUMBERS
        {"text": "What comes after 1?", "option_a": "2", "option_b": "3", "option_c": "4", "option_d": "0", "correct_option": "A", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes after 5?", "option_a": "4", "option_b": "6", "option_c": "7", "option_d": "8", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes before 10?", "option_a": "8", "option_b": "9", "option_c": "11", "option_d": "12", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes after 19?", "option_a": "18", "option_b": "21", "option_c": "20", "option_d": "22", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 1 + 1?", "option_a": "1", "option_b": "2", "option_c": "3", "option_d": "4", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 2 + 2?", "option_a": "2", "option_b": "3", "option_c": "4", "option_d": "5", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 5 + 0?", "option_a": "0", "option_b": "10", "option_c": "5", "option_d": "6", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "How many fingers do you have on one hand?", "option_a": "4", "option_b": "5", "option_c": "6", "option_d": "10", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes before 5?", "option_a": "3", "option_b": "6", "option_c": "4", "option_d": "7", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes after 99?", "option_a": "98", "option_b": "100", "option_c": "101", "option_d": "90", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 3 + 2?", "option_a": "4", "option_b": "5", "option_c": "6", "option_d": "7", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 10 - 1?", "option_a": "8", "option_b": "9", "option_c": "11", "option_d": "10", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes after 12?", "option_a": "11", "option_b": "13", "option_c": "14", "option_d": "15", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What shape is a coin?", "option_a": "Square", "option_b": "Triangle", "option_c": "Circle", "option_d": "Star", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "What shape has three sides?", "option_a": "Square", "option_b": "Circle", "option_c": "Rectangle", "option_d": "Triangle", "correct_option": "D", "difficulty": "KIDS", "category": "Math"},
        {"text": "What shape is a standard door?", "option_a": "Circle", "option_b": "Triangle", "option_c": "Rectangle", "option_d": "Star", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "How many wheels does a bicycle have?", "option_a": "1", "option_b": "2", "option_c": "3", "option_d": "4", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "How many wheels does a car have?", "option_a": "2", "option_b": "3", "option_c": "4", "option_d": "6", "correct_option": "C", "difficulty": "KIDS", "category": "Math"},
        {"text": "What comes before 50?", "option_a": "48", "option_b": "49", "option_c": "51", "option_d": "52", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},
        {"text": "What is 4 - 2?", "option_a": "1", "option_b": "2", "option_c": "3", "option_d": "4", "correct_option": "B", "difficulty": "KIDS", "category": "Math"},

        # CATEGORY: ANIMALS
        {"text": "Which animal says 'Meow'?", "option_a": "Dog", "option_b": "Cat", "option_c": "Cow", "option_d": "Sheep", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal says 'Moo'?", "option_a": "Horse", "option_b": "Pig", "option_c": "Cow", "option_d": "Duck", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal says 'Quack'?", "option_a": "Duck", "option_b": "Chicken", "option_c": "Dog", "option_d": "Cat", "correct_option": "A", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal says 'Bhow Bhow'?", "option_a": "Cat", "option_b": "Lion", "option_c": "Tiger", "option_d": "Dog", "correct_option": "D", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal gives us milk?", "option_a": "Dog", "option_b": "Lion", "option_c": "Cow", "option_d": "Cat", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which bird can swim but cannot fly?", "option_a": "Eagle", "option_b": "Parrot", "option_c": "Penguin", "option_d": "Pigeon", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal has a long trunk?", "option_a": "Giraffe", "option_b": "Elephant", "option_c": "Rhino", "option_d": "Hippo", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal has a very long neck?", "option_a": "Zebra", "option_b": "Giraffe", "option_c": "Lion", "option_d": "Bear", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal hops and loves carrots?", "option_a": "Dog", "option_b": "Cat", "option_c": "Rabbit", "option_d": "Cow", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal is known as the king of the jungle?", "option_a": "Elephant", "option_b": "Lion", "option_c": "Tiger", "option_d": "Monkey", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal has black and white stripes?", "option_a": "Horse", "option_b": "Zebra", "option_c": "Cow", "option_d": "Tiger", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "What animal lives in a web?", "option_a": "Spider", "option_b": "Bee", "option_c": "Ant", "option_d": "Bird", "correct_option": "A", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which insect makes honey?", "option_a": "Ant", "option_b": "Spider", "option_c": "Bee", "option_d": "Butterfly", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal is very slow and carries a shell?", "option_a": "Cheetah", "option_b": "Rabbit", "option_c": "Snail", "option_d": "Dog", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which pet loves to catch mice?", "option_a": "Dog", "option_b": "Cat", "option_c": "Parrot", "option_d": "Fish", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which bird is green and can mimic human voice?", "option_a": "Crow", "option_b": "Pigeon", "option_c": "Parrot", "option_d": "Eagle", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal has a pouch for its baby?", "option_a": "Kangaroo", "option_b": "Bear", "option_c": "Tiger", "option_d": "Monkey", "correct_option": "A", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which animal loves to eat bananas and jump on trees?", "option_a": "Elephant", "option_b": "Monkey", "option_c": "Lion", "option_d": "Cow", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which fish is known for being very playful and smart?", "option_a": "Shark", "option_b": "Dolphin", "option_c": "Goldfish", "option_d": "Whale", "correct_option": "B", "difficulty": "KIDS", "category": "Animals"},
        {"text": "Which insect has beautiful, colorful wings?", "option_a": "Ant", "option_b": "Bee", "option_c": "Butterfly", "option_d": "Spider", "correct_option": "C", "difficulty": "KIDS", "category": "Animals"},

        # CATEGORY: COLORS & NATURE
        {"text": "What color is the sky on a clear day?", "option_a": "Red", "option_b": "Green", "option_c": "Blue", "option_d": "Yellow", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is the grass?", "option_a": "Blue", "option_b": "Green", "option_c": "Red", "option_d": "Yellow", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is a ripe apple usually?", "option_a": "Blue", "option_b": "Red", "option_c": "Black", "option_d": "Purple", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is a banana?", "option_a": "Red", "option_b": "Yellow", "option_c": "Blue", "option_d": "Green", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is milk?", "option_a": "Black", "option_b": "White", "option_c": "Green", "option_d": "Blue", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is coal?", "option_a": "White", "option_b": "Red", "option_c": "Black", "option_d": "Green", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "What color is a sunflower?", "option_a": "Red", "option_b": "Blue", "option_c": "Yellow", "option_d": "Purple", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "How many colors are in a rainbow?", "option_a": "5", "option_b": "6", "option_c": "7", "option_d": "8", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "What shines brightly in the sky during the day?", "option_a": "Moon", "option_b": "Sun", "option_c": "Stars", "option_d": "Clouds", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What twinkles in the night sky?", "option_a": "Sun", "option_b": "Clouds", "option_c": "Stars", "option_d": "Birds", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "What do we drink when we are thirsty?", "option_a": "Sand", "option_b": "Water", "option_c": "Air", "option_d": "Fire", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What falls from the clouds when it rains?", "option_a": "Rocks", "option_b": "Leaves", "option_c": "Water drops", "option_d": "Sand", "correct_option": "C", "difficulty": "KIDS", "category": "Science"},
        {"text": "What is the color of a strawberry?", "option_a": "Blue", "option_b": "Green", "option_c": "Yellow", "option_d": "Red", "correct_option": "D", "difficulty": "KIDS", "category": "Science"},
        {"text": "What is the color of an orange?", "option_a": "Apple", "option_b": "Orange", "option_c": "Banana", "option_d": "Grape", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},
        {"text": "What do we use an umbrella for?", "option_a": "To sleep", "option_b": "Rain", "option_c": "To eat", "option_d": "To write", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "Which season is very hot?", "option_a": "Winter", "option_b": "Autumn", "option_c": "Summer", "option_d": "Spring", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "Which season is very cold?", "option_a": "Summer", "option_b": "Spring", "option_c": "Winter", "option_d": "Monsoon", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What do you wear on your hands when it's cold?", "option_a": "Socks", "option_b": "Gloves", "option_c": "Shoes", "option_d": "Hat", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the color of a brinjal (eggplant)?", "option_a": "Purple", "option_b": "Red", "option_c": "Yellow", "option_d": "White", "correct_option": "A", "difficulty": "KIDS", "category": "Science"},
        {"text": "What do trees grow from?", "option_a": "Rocks", "option_b": "Seeds", "option_c": "Plastic", "option_d": "Paper", "correct_option": "B", "difficulty": "KIDS", "category": "Science"},

        # CATEGORY: OPPOSITES & GENERAL KNOWLEDGE
        {"text": "What is the opposite of 'Hot'?", "option_a": "Warm", "option_b": "Boiling", "option_c": "Cold", "option_d": "Sunny", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Big'?", "option_a": "Large", "option_b": "Huge", "option_c": "Small", "option_d": "Tall", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Up'?", "option_a": "Left", "option_b": "Right", "option_c": "Down", "option_d": "Over", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Fast'?", "option_a": "Quick", "option_b": "Slow", "option_c": "Speedy", "option_d": "Rapid", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Day'?", "option_a": "Morning", "option_b": "Afternoon", "option_c": "Night", "option_d": "Evening", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Happy'?", "option_a": "Glad", "option_b": "Joyful", "option_c": "Sad", "option_d": "Funny", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Boy'?", "option_a": "Man", "option_b": "Girl", "option_c": "Woman", "option_d": "Baby", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What is the opposite of 'Good'?", "option_a": "Nice", "option_b": "Bad", "option_c": "Happy", "option_d": "Sad", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "How many days are in a week?", "option_a": "5", "option_b": "6", "option_c": "7", "option_d": "8", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "Which day comes after Sunday?", "option_a": "Tuesday", "option_b": "Monday", "option_c": "Friday", "option_d": "Wednesday", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "Which day comes before Friday?", "option_a": "Wednesday", "option_b": "Saturday", "option_c": "Thursday", "option_d": "Monday", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What do we use to see?", "option_a": "Ears", "option_b": "Nose", "option_c": "Eyes", "option_d": "Mouth", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What do we use to hear?", "option_a": "Eyes", "option_b": "Ears", "option_c": "Hands", "option_d": "Legs", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What do we use to smell things?", "option_a": "Eyes", "option_b": "Ears", "option_c": "Nose", "option_d": "Mouth", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "What do you use to write on paper?", "option_a": "Spoon", "option_b": "Pencil", "option_c": "Shoe", "option_d": "Comb", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What do you read?", "option_a": "Shoe", "option_b": "Book", "option_c": "Plate", "option_d": "Cup", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "What do you wear on your feet?", "option_a": "Hat", "option_b": "Gloves", "option_c": "Shoes", "option_d": "Shirt", "correct_option": "C", "difficulty": "KIDS", "category": "General"},
        {"text": "Where do you go to study?", "option_a": "Hospital", "option_b": "School", "option_c": "Market", "option_d": "Park", "correct_option": "B", "difficulty": "KIDS", "category": "General"},
        {"text": "Which vehicle flies in the sky?", "option_a": "Train", "option_b": "Bus", "option_c": "Car", "option_d": "Airplane", "correct_option": "D", "difficulty": "KIDS", "category": "General"},
        {"text": "Which vehicle runs on tracks?", "option_a": "Airplane", "option_b": "Train", "option_c": "Bicycle", "option_d": "Boat", "correct_option": "B", "difficulty": "KIDS", "category": "General"}
    ]

    count = 0
    for q in kids_questions:
        obj, created = Question.objects.get_or_create(
            text=q['text'],
            defaults={
                'option_a': q['option_a'],
                'option_b': q['option_b'],
                'option_c': q['option_c'],
                'option_d': q['option_d'],
                'correct_option': q['correct_option'],
                'difficulty': q['difficulty'],
            }
        )
        if created:
            count += 1

    print(f"Successfully seeded {count} NEW Kids questions!")

if __name__ == '__main__':
    seed_data()