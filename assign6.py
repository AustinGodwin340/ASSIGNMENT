students = {"Godwin", "Chisom", "Onyiyechi", "Akachi", "Alozie",
    "Emmanuel", "Samuel", "Ruth", "Ebuka", "Dimgba"}
print(students)

#LOOKING FOR STUDENT WHO ATTENDED ALL THE THREE DAYS
#WE WILL EMPLOY THE &(INTERSECTION) OPERATOR
monday = {"Godwin", "Chisom", "Onyiyechi", "Akachi", "Alozie",
    "Emmanuel"}
tuesday = {"Godwin", "Chisom", "Onyiyechi", "Akachi", "Alozie"}
wednesday = {"Godwin", "Chisom", "Ebuka", "Samuel", "Ruth"}
all_days = monday & tuesday & wednesday
print(all_days)

#FOR HERE WE WILL SUBTRACT STUDENTS WHO ATTENDED ALL THREE DAYS FROM THE CLASS LIST
missed_at_least_one = students - all_days
print("Missed at least one day:")
print(missed_at_least_one)

#WE WILL NEED TO MINUS TUESDAY AND WEDNESDAY FROM MONDAY, MONDAY AND WEDNESDAY FROM TUESDAY, AND MONDAY AND TUESDAY FROM WEDNESDAY TO GET THOSE WHO ATTENDED ONES
only_once = (
    (monday - tuesday - wednesday) 
            
    | (tuesday - monday - wednesday) 
             
    | (wednesday - monday - tuesday)
)

print("Attended only once:")
print(only_once)

#IT IS IMPORTANT WE ADD "ATTENDED_ANY"IN OTHER TO GET THOSE WHO NEVER ATTENDED SUBSEQUENTLY
attended_any = monday | tuesday | wednesday
print(attended_any)

never_attended = students - attended_any
print("Never attended:")
print(never_attended)