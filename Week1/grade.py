score = int(input("Score: "))

if score >= 90 and score <= 100:
    print("Grade: A")
elif 80 <= score < 90:
    # can be chained together
    print("Grade: B")
else:
    print("Grade: F")
# can be improved
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")
# 如果都用 if 这种方法则不成立，因为会把所有的条件都检查一遍
