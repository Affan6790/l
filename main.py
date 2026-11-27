name = input("Enter your real name: ")
gadget = input("Enter your favourite gadget: ")
person_name = name
club_name = gadget
target_month=12
height_m=1.65
is_active=True
goal_number = target_month
goal_count = 12
speed_rating = 9.5


print("My Personal Goal Plan")
print("Name:", name, "-> type:", type(name))
print("Gadget:", gadget, "-> type:", type(gadget))
print("Goal Number:", goal_number, "-> type:", type(goal_number))
print("Speed Rating:", speed_rating, "-> type:", type(speed_rating))
print("Goal Count:", goal_count, "-> type:", type(goal_count))
print("Height (m):", height_m, "-> type:", type(height_m))
print("Is Active:", is_active, "-> type:", type(is_active))
goal_number_text = str(goal_number)
goal_count_text = str(goal_count)
speed_rating_text = str(speed_rating)
status_text = str(is_active)
print("Goal Number as text:", goal_number_text, "-> type:", type(goal_number_text))
print("Goal Count as text:", goal_count_text, "-> type:", type(goal_count_text))
print("Speed Rating as text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("Status as text:", status_text, "-> type:", type(status_text))
first_three=name[0:3]
last_letter=name[-1]
code_name = first_three + last_letter
print("First 3 letters of name:", first_three)
print("Last letter of name:", last_letter)
print("Secret Code name:", code_name)

reversed_gadget = gadget[::-1]
print("Reversed Gadget Name:", reversed_gadget)

badge_line_1 = "CODE " + code_name.upper()
badge_line_2 = "ID " + goal_number_text + " | GOALS: " + goal_count_text
badge_line_3 = "RATING " + speed_rating_text + " | ACTIVE: " + status_text
badge_line_4 = "SECRET GADGET CODE " + reversed_gadget.upper()

print("")

print("===== PERSONAL BADGE =====")

print(badge_line_1)

print(badge_line_2)

print(badge_line_3)

print(badge_line_4)

print("===============================")