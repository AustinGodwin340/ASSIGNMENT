contacts = ["Rita", "rita ", "mum", "MUM", " Ikenna", "Ikenna", "MMesoma", "mmesoma", "Blessing", "Blessing ", "David", "Olive", "Ifeanyi", "Dangogo", "Samuel", "Mike", "Victor", "Favour", "Precious", "Mercy"]
print(contacts)
cleaned_contacts = []
seen = set()
duplicates = set()
for contact in contacts:
    clean_name = contact.strip().title()

    if clean_name in seen:
        duplicates.add(clean_name)
    else:
        seen.add(clean_name)
        cleaned_contacts.append(clean_name)
name = " Rita "
print(name.strip())  
name = "aDA"
print(name.title())
print("cleaned contact listc")

for contact in cleaned_contacts:
    print(contact)

print("\nduplicate contact")

for duplicate in duplicates:
    print(duplicate)

print("\nTotal Original Contacts:", len(contacts))
print("Total Clean Contacts:", len(cleaned_contacts))
print("Total Duplicates Found:", len(duplicates))