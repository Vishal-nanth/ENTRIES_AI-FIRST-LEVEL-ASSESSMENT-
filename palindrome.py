text = input("Enter a string: ")
text = text.replace(" ", "")
text = text.replace(",", "")
text = text.lower()
if text == text[::-1]:
    print("True")
else:
    print("False")
