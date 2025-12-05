from pyscript import document, display

clubinfo = { #dictionary to hold club information
    "Math Club": {
        "clubname":"Math Club",
        "description":"A club for math enthusiasts",
        "meetingtime":"Monday 3:00 PM - 4:30 PM",
        "location":"Room 404",
        "clubmoderator":"Mr. Nicole Gabuya",
        "membersnum":"15"
    },
    "Marching Band": {
        "clubname":"Marching Band",
        "description":"A club for music lovers",
        "meetingtime":"Tuesday and Wednesday 3:00 PM - 4:30 PM",
        "location":"Band Room",
        "clubmoderator":"Mr. Emilio Alumno",
        "membersnum":"30"
    },
    "Glee Club": {
        "clubname":"Glee Club",
        "description":"A club for singers and performers",
        "meetingtime":"Monday 3:00 PM - 5:00 PM",
        "location":"High School Music Room",
        "clubmoderator":"Mr. Denver Martin",
        "membersnum":"20"
    },
    "Science Club": {
        "clubname":"Science Club",
        "description":"A club for science enthusiasts",
        "meetingtime":"Tuesday 3:00 PM - 4:00 PM",
        "location":"Room 404",
        "clubmoderator":"Ms. Jameelyn Maramag",
        "membersnum":"18"
    },
    "Dance Club": {
        "clubname":"Dance Club",
        "description":"A club for dancers",
        "meetingtime":"Tuesday 3:00 PM - 5:00 PM",
        "location":"Teatro Preciosa",
        "clubmoderator":"Mr. Alfred Cases",
        "membersnum":"25"
    },
    "Comm Arts Club": {
        "clubname":"Communications Arts Club",
        "description":"A club for communication arts enthusiasts",
        "meetingtime":"Wednesday 3:00 PM - 4:00 PM, Friday 3:00 PM - 4:00 PM",
        "location":"Room 406",
        "clubmoderator":"Ms. Yannis Fernandez",
        "membersnum":"22"
    } 
}


def showclubinfo(e):
    selected = document.getElementById("clubselect").value #get selected club
    
    if selected in clubinfo:
        info = clubinfo[selected] #retrieve club info from dictionary
        #update HTML elements with club info
        
        document.getElementById("clubname").innerText = "Club: " + info["clubname"] #update club name
        document.getElementById("description").innerText = "Description: " + info["description"]
        document.getElementById("meetingtime").innerText = "Meeting Time: " + info["meetingtime"]
        document.getElementById("location").innerText = "Location: " + info["location"]
        document.getElementById("clubmoderator").innerText = "Moderator: " + info["clubmoderator"]
        document.getElementById("membersnum").innerText = "Members: " + info["membersnum"]
    else:
        # Clear text if no selection
        for field in ["clubname","description","meetingtime","location","clubmoderator","membersnum"]: #list of fields to clear
            document.getElementById(field).innerText = ""