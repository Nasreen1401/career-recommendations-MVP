print("=== Career Recommendation System ===")

education = input("Enter your education (Science/Commerce/Arts): ").lower()
interest = input("Enter your interest (Coding/Design/Business/Teaching): ").lower()
skill = input("Enter your main skill: ").lower()

print("\n--- Recommended Careers ---")

if education == "science" and interest == "coding":
    print("1. Software Developer")
    print("2. Data Scientist")

elif education == "commerce" and interest == "business":
    print("1. Business Analyst")
    print("2. Chartered Accountant")

elif education == "arts" and interest == "teaching":
    print("1. Teacher")
    print("2. Professor")

elif interest == "design":
    print("1. Graphic Designer")
    print("2. UI/UX Designer")

else:
    print("1. Career Counselor")
    print("2. Explore Skill Development Courses")

print("\nThank you for using Career Recommendation System!")