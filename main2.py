from pyscript import document

def showclub(e=None):
    club = document.getElementById("club").value

    obmcclubs = {
        "varsity": "Varsity\nDescription: Team sports and competitions.\nMeeting Time: Monday 3:00 PM\nLocation: Quadrangle\nModerator: Ms. Cristobal\nNumber of Members: 20",
        "math": "Math Club\nDescription: Fun with numbers and puzzles.\nMeeting Time: Tuesday 2:00 PM\nLocation: Room 401\nModerator: Sir Layug\nNumber of Members: 10",
        "ict": "ICT Club\nDescription: ICT skills and coding projects.\nMeeting Time: Wednesday 3:00 PM\nLocation: Computer Lab\nModerator: Sir Santos\nNumber of Members: 8",
        "glee": "Glee Club\nDescription: Singing and performing arts club.\nMeeting Time: Wednesday 2:30 PM\nLocation: Teatro Maximo\nModerator: Sir Balajadia\nNumber of Members: 25"
    }

    document.getElementById("cluboutput").innerText = obmcclubs.get(club)
