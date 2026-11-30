print("=" * 40)
print("       CYBER SECURITY CHECKER")
print("=" * 40)

questions = [
    "Do you use strong unique passwords?",
    "Is Two-Factor Authentication enabled?",
    "Do you avoid unknown links?",
    "Do you update your apps regularly?",
    "Do you avoid sharing OTP codes?"
]

score = 0

for q in questions:
    print("\n" + q)
    answer = input("Your answer (y/n): ").strip().lower()

    if answer == "y":
        score += 20

print("\n" + "=" * 40)
print("         SECURITY REPORT")
print("=" * 40)

print("Total score:", score, "/ 100")

if score >= 80:
    print("Result: GOOD SECURITY HABITS")
elif score >= 40:
    print("Result: NEEDS IMPROVEMENT")
else:
    print("Result: LEARN MORE ABOUT SECURITY")

print("=" * 40)
print("       CHECK COMPLETED")
print("=" * 40)
