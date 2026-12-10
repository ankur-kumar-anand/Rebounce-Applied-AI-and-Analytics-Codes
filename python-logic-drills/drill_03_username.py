# Drill 3: builds initials and a username from a messy full name.

full_name = "  asha   verma  "
birth_year = 1999

parts=full_name.strip().split()

part1=(parts[0][0].upper())
part2=(parts[1][0].upper())
part3=parts[0].lower()

Dob=(str(birth_year))


print(f"Initials: {part1}.{part2}.")
print(f"Username: {part3}{Dob[2:4]}")


# Expected:
# Initials: A.V.
# Username: asha99
