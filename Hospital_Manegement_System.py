print("......  * WEL-COME *  .....")
print("...  * Universe Hospital *  ...")

patient={}
doctor=()
room=()
days=0
total=0


while True:
    print(".....  *  Hospital Management System  *  .....")
    print("1.Admit Patient")
    print("2.Choose Doctor")
    print("3.Choose Room")
    print("4.Genrate Final Bill")
    print("5. Exit")
    
    choice=int(input("Enter The Choice :- "))
    # Patient Addmission Section (Means patient Patient Id, Name, Age, Address)
    if choice==1:
        Patient_Id = int(input("Enter Unique Patient Id :- "))
        Name = input("Enter Patient Name :- ")
        Age = int (input("Enter Patient Age :- "))
        Address = input("Enter Patient Address :- ")
        Patient_disease=input("Enter Your Problem :-")
        patient={"Patient_Id":Patient_Id,"Name":Name,"Age":Age,"Address":Address,"Patient_disease":Patient_disease} 
        print(".......Patient Addmitted Successfully......! ")
        
    #Choose Doctor(Add Doctor Name, fees)
    elif choice==2:
        doctors_list={
            1:("Dr.Gaurav Kuvar","Cardiologist",1000),
            2:("Dr.Adinath Kumawat","Neurologist",1200),
            3:("Dr.Sushant Bhosale","Orthopedic",800),
            4:("Dr.Sandesh Gend","Dentist",500),
            5:("Dr.Pranav Malkar","General Physician",900),
            6:("Dr. Sanket Kunde","Psychiatrist",900),
            7:("Dr. Dishank Mahajan","Oncologist",2000),
            8:("Dr.Vaishnavi Hepat","Dermatologist",600),
            9:("Dr.Ankita Kenjale","Pediatricians",800),
            10:("Dr. Ankit Kumar","Nephrologist",900)
        }  
        print("\n Available Doctor :- ")
        for key, values in doctors_list.items():
            print(key,values[0],"-", values[1],"Fees:-",values[2])
            
        d=int(input("Enter The Choice Of Doctor (1-10) :- "))
        if d in doctors_list:
            doctor=doctors_list[d]
        else:
            doctor=("Not Found","-",0)
        print("Doctor Select :- ", doctor[0])
        print(".......Doctor Appointment Fix Successfully......! ")
    # Room Selection (Add Room type, rate, facility)
    elif choice==3:
          rooms = {
            1: ("General Ward", 1000, ["Shared Room", "Basic Bed","Doctor Visit 2 Times a day","all basic Needs"]),
            2: ("ICU", 5000, ["Life Support","Ventilator", "24/7 Oxygen supply", "24/7 Monitoring"]),
            3: ("Private Room", 3000, [" Manual Single Bed", "TV", "Fan","24/7 Monitoring",]),
            4: ("Private AC Room", 4000, [" Automatic Single Bed", "TV", "AC","24/7 Monitoring"]),
            5: ("Deluxe Room", 6000, [" Automatic Luxury Bed", "AC", "TV", "Fridge","24/7 Monitoring"])
        }    
          print("\n Available Rooms :- ")
          for key,values in rooms.items():
              print(key,values[0],"-Rs.",values[1],"Per Day")
              print("Facilities :- ",",".join(values[2]))
          r=int(input("Enter The Room Choice (1-5) :- "))
          if r in rooms:
              room=rooms[r]
              days=int(input("Enter The Number Of Days Stay :- "))
          else:
              room=("Not Found","-",0)
          print("Selected Room :- ",room[0]) 
          print("......Room Fix Successfully.......")
          
    #generated Bill
    elif choice==4:
        if patient and doctor and room and days > 0:
            
            subtotal = doctor[2] + (room[1] * days)
            # Insurance
            insurance=input("Patient have insurance? (yes/no) :- ")
            insurance_discount=0
            if insurance=="yes":
                insurance_discount=5000
                print("Insurance Applied = RS.5000")
            else:
                print("Insurance Not Applied")    
                
            #Discount Formula but discount fix not user choice
            discount_percent = 10
            discount_Amount = (subtotal*discount_percent)/100
            
            #gst formula also gst fix 
            GST_Percent = 5
            GST_Amount = ((subtotal-discount_Amount)*GST_Percent)/100
            
            total= subtotal - discount_Amount -insurance_discount + GST_Amount 

            print("\n...... Final Bill..........!")
            print("Patient_Id :- ", patient["Patient_Id"])
            print("Patient Name :- ", patient["Name"])
            print("Age :- ", patient["Age"]) 
            print("Address :- ", patient["Address"])
            print("Patient_disease :- ", patient["Patient_disease"])
            print("Doctor :- ", doctor[0],"-",doctor[1],"Fees :-", doctor[2])
            print("Room :- ",room[0], "- Rs.",room[1],"per day")
            print("Facilities   :", ", ".join(room[2]))  
            print("No. Of Days Stay :- ", days)
            print("===========================")
            
            print("Total Amount :- Rs.",subtotal)
            print("Insurance Discount :- Rs.",insurance_discount)
            print("Total Discount Applied (10%) Amount Discount Amount :- .Rs ",discount_Amount)
            print("Applied Gst Upto (5%) Amount :- .Rs ",GST_Amount)
            
            print("=============================")
            
            print("Payable Amount :- Rs.",total)
            
            print("========================")
            print("......Bill Generated......")
        else:
            print("First Completed All Process.....!")
    elif choice==5:
        print("Exit") 
        print(".......Thank You......!")
        break
    else:
        print(".........Invalid Choice .......!") 
        print("Visit Again.....Thank You...!")
                       
                               