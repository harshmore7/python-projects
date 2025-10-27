def quiz_game():
    # Store at least 5 questions and answers using a dictionary
    questions = {
        1: {
            "question": "What is the capital of France?",
            "answer": "Paris",
            "hint": "It's known as the City of Light"
        },
        2: {
            "question": "Which planet is known as the Red Planet?",
            "answer": "Mars",
            "hint": "It's the fourth planet from the Sun"
        },
        3: {
            "question": "What is the largest mammal in the world?",
            "answer": "Blue Whale",
            "hint": "It lives in the ocean"
        },
        4: {
            "question": "In which year did World War II end?",
            "answer": "1945",
            "hint": "It ended in the mid-1940s"
        },
        5: {
            "question": "Who painted the Mona Lisa?",
            "answer": "Leonardo da Vinci",
            "hint": "He was also a famous inventor"
        },
        6: {
            "question": "What is the chemical symbol for gold?",
            "answer": "Au",
            "hint": "It starts with 'A'"
        },
        7: {
            "question": "How many continents are there on Earth?",
            "answer": "7",
            "hint": "It's a single-digit number"
        }
    }
    
    print("🎯 Welcome to the Quiz Game! 🎯")
    print("=" * 50)
    print("Rules:")
    print("- Answer each question to the best of your ability")
    print("- Type 'quit' at any time to exit the quiz")
    print("- Type 'hint' for a helpful hint")
    print("- Your score will be shown at the end")
    print("=" * 50)
    
    # Use while loop to replay the quiz if the user wants
    while True:
        score = 0
        total_questions = len(questions)
        
        print(f"\nStarting quiz with {total_questions} questions...")
        print("Good luck!\n")
        
        # Use a for loop to ask each question one by one
        for question_num, question_data in questions.items():
            while True:
                print(f"Question {question_num}: {question_data['question']}")
                user_answer = input("Your answer: ").strip()
                
                # If user types "quit" → use break to stop the quiz early
                if user_answer.lower() == "quit":
                    print("\nQuiz stopped by user.")
                    break
                
                # Handle hint requests
                if user_answer.lower() == "hint":
                    print(f"💡 Hint: {question_data['hint']}")
                    continue
                
                # Use continue for skipping invalid inputs
                if not user_answer:
                    print("Please enter an answer or type 'quit' to exit.\n")
                    continue
                
                # Check if answer is correct (case-insensitive)
                if user_answer.lower() == question_data['answer'].lower():
                    # Use if condition to give +1 for each correct answer
                    score += 1
                    print("✅ Correct! Well done!\n")
                else:
                    print(f"❌ Incorrect. The right answer is: {question_data['answer']}\n")
                break
            
            # Break out of question loop if user quit
            if user_answer.lower() == "quit":
                break
        
        # Show final score after all questions
        print("=" * 50)
        print("📊 QUIZ RESULTS")
        print("=" * 50)
        
        if user_answer.lower() == "quit":
            questions_answered = question_num - 1
            if questions_answered > 0:
                print(f"Questions answered: {questions_answered}")
                print(f"Your score: {score}/{questions_answered}")
                percentage = (score / questions_answered) * 100
                print(f"Success rate: {percentage:.1f}%")
        else:
            print(f"Total questions: {total_questions}")
            print(f"Your score: {score}/{total_questions}")
            percentage = (score / total_questions) * 100
            print(f"Success rate: {percentage:.1f}%")
            
            # Performance feedback
            if percentage == 100:
                print("🎉 Perfect score! You're a genius! 🎉")
            elif percentage >= 80:
                print("🌟 Excellent performance! 🌟")
            elif percentage >= 60:
                print("👍 Good job! 👍")
            elif percentage >= 40:
                print("📚 Not bad, keep learning! 📚")
            else:
                print("💪 Don't give up! Try again! 💪")
        
        print("=" * 50)
        
        # Ask if user wants to play again
        play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y', 'yeah', 'yep']:
            print("\nThank you for playing! Goodbye! 👋")
            break
        else:
            print("\nGreat! Let's play again! 🔄")

# Enhanced version with categories and difficulty levels
def enhanced_quiz_game():
    # Multiple categories of questions
    quiz_categories = {
        "science": {
            1: {
                "question": "What is the chemical symbol for water?",
                "answer": "H2O",
                "difficulty": "easy"
            },
            2: {
                "question": "Which gas do plants absorb from the atmosphere?",
                "answer": "Carbon Dioxide",
                "difficulty": "easy"
            },
            3: {
                "question": "What is the speed of light in vacuum?",
                "answer": "299792458 m/s",
                "difficulty": "hard"
            }
        },
        "history": {
            1: {
                "question": "Who was the first president of the United States?",
                "answer": "George Washington",
                "difficulty": "easy"
            },
            2: {
                "question": "In which year did the Titanic sink?",
                "answer": "1912",
                "difficulty": "medium"
            },
            3: {
                "question": "Which ancient civilization built the Machu Picchu?",
                "answer": "Inca",
                "difficulty": "medium"
            }
        },
        "geography": {
            1: {
                "question": "What is the longest river in the world?",
                "answer": "Nile",
                "difficulty": "medium"
            },
            2: {
                "question": "Which country has the largest population?",
                "answer": "China",
                "difficulty": "medium"
            },
            3: {
                "question": "What is the smallest country in the world?",
                "answer": "Vatican City",
                "difficulty": "hard"
            }
        }
    }
    
    print("🚀 Welcome to the Enhanced Quiz Game! 🚀")
    print("=" * 60)
    
    while True:
        # Category selection
        print("\nAvailable categories:")
        categories = list(quiz_categories.keys())
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category.title()}")
        
        try:
            cat_choice = int(input(f"\nChoose a category (1-{len(categories)}): "))
            if 1 <= cat_choice <= len(categories):
                selected_category = categories[cat_choice - 1]
            else:
                print("Invalid choice. Defaulting to Science.")
                selected_category = "science"
        except ValueError:
            print("Invalid input. Defaulting to Science.")
            selected_category = "science"
        
        questions = quiz_categories[selected_category]
        score = 0
        
        print(f"\nStarting {selected_category.title()} Quiz!")
        print(f"Number of questions: {len(questions)}")
        print("Type 'quit' to exit, 'hint' for help, or 'skip' to skip a question\n")
        
        # Use a for loop to ask each question one by one
        for question_num, question_data in questions.items():
            while True:
                difficulty_emoji = {
                    "easy": "🟢",
                    "medium": "🟡", 
                    "hard": "🔴"
                }
                emoji = difficulty_emoji.get(question_data['difficulty'], "⚪")
                
                print(f"Q{question_num} {emoji}: {question_data['question']}")
                print(f"Difficulty: {question_data['difficulty'].title()}")
                
                user_answer = input("Your answer: ").strip()
                
                # If user types "quit" → use break to stop the quiz early
                if user_answer.lower() == "quit":
                    print("\nQuiz stopped by user.")
                    break
                
                # Handle hint requests
                if user_answer.lower() == "hint":
                    # Use pass statement for any future logic placeholder
                    # This could be expanded with a proper hint system
                    pass  # Placeholder for future hint system implementation
                    print("🤔 Hint system coming soon! Try your best!")
                    continue
                
                # Handle skip functionality
                if user_answer.lower() == "skip":
                    print("⏭️ Question skipped.\n")
                    break
                
                # Use continue for skipping invalid inputs
                if not user_answer:
                    print("Please enter an answer, type 'skip' to skip, or 'quit' to exit.\n")
                    continue
                
                # Check if answer is correct
                if user_answer.lower() == question_data['answer'].lower():
                    # Use if condition to give +1 for each correct answer
                    score += 1
                    print("✅ Correct! Excellent!\n")
                else:
                    print(f"❌ Incorrect. The right answer is: {question_data['answer']}\n")
                break
            
            # Break out of question loop if user quit
            if user_answer.lower() == "quit":
                break
        
        # Show final score after all questions
        print("=" * 50)
        print("📊 QUIZ RESULTS")
        print("=" * 50)
        print(f"Category: {selected_category.title()}")
        
        if user_answer.lower() == "quit":
            questions_answered = question_num - 1
            if questions_answered > 0:
                print(f"Questions answered: {questions_answered}")
                print(f"Your score: {score}/{questions_answered}")
        else:
            print(f"Total questions: {len(questions)}")
            print(f"Your score: {score}/{len(questions)}")
            percentage = (score / len(questions)) * 100
            print(f"Success rate: {percentage:.1f}%")
            
            # Category-specific feedback
            if selected_category == "science":
                if score == len(questions):
                    print("🔬 Science wizard! You know your elements!")
            elif selected_category == "history":
                if score == len(questions):
                    print("🏛️ History master! The past has no secrets from you!")
            elif selected_category == "geography":
                if score == len(questions):
                    print("🌍 Geography expert! You know the world map by heart!")
        
        print("=" * 50)
        
        # Ask if user wants to play again
        while True:
            play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
            if play_again in ['yes', 'y', 'yeah', 'yep']:
                print("\nAwesome! Let's go again! 🔄")
                break
            elif play_again in ['no', 'n', 'nope']:
                print("\nThanks for playing the Enhanced Quiz Game! 👋")
                return
            else:
                print("Please enter 'yes' or 'no'.")
                continue

# Simple version with only basic requirements
def simple_quiz():
    # Store at least 5 questions and answers using a dictionary
    questions = {
        1: {"question": "What is 2 + 2?", "answer": "4"},
        2: {"question": "What is the color of the sky?", "answer": "Blue"},
        3: {"question": "How many days are in a week?", "answer": "7"},
        4: {"question": "What is the opposite of hot?", "answer": "Cold"},
        5: {"question": "Which animal is known as the king of the jungle?", "answer": "Lion"}
    }
    
    print("Welcome to Simple Quiz!")
    print("Type 'quit' to exit at any time.\n")
    
    score = 0
    
    # Use a for loop to ask each question one by one
    for q_num, q_data in questions.items():
        user_answer = input(f"Q{q_num}: {q_data['question']} ").strip()
        
        # If user types "quit" → use break to stop the quiz early
        if user_answer.lower() == "quit":
            print("Quiz ended early.")
            break
        
        # Use if condition to give +1 for each correct answer
        if user_answer.lower() == q_data['answer'].lower():
            score += 1
            print("Correct!")
        else:
            print(f"Wrong! Correct answer: {q_data['answer']}")
    
    # Show final score after all questions
    questions_answered = min(q_num, len(questions))
    print(f"\nYour final score: {score}/{questions_answered}")

# Main menu to choose quiz version
if __name__ == "__main__":
    print("🎮 QUIZ GAME APPLICATION 🎮")
    print("=" * 40)
    print("Choose a version:")
    print("1. Basic Quiz Game")
    print("2. Enhanced Quiz Game") 
    print("3. Simple Quiz (Minimal)")
    
    try:
        choice = input("Enter your choice (1-3): ").strip()
        if choice == "1":
            quiz_game()
        elif choice == "2":
            enhanced_quiz_game()
        elif choice == "3":
            simple_quiz()
        else:
            print("Invalid choice. Starting Basic Quiz Game.")
            quiz_game()
    except KeyboardInterrupt:
        print("\n\nGame interrupted. Thanks for playing!")