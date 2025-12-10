from js import document

#simple dictionary to hold club information, took so long...
ClubInfo = {
    "Marching Band Club": {
        "description": "Instrumental and marching band. Practices and performs at school events.",
        "meeting": "Mondays, Tuesdays, Wednesdays, 3:00 - 4:30 PM",
        "location": "Marching Band Room",
        "moderator": "Mr. Alumno",
        "members": 42,
    },
    "Math Club": {
        "description": "Problem-solving, competitions, and math puzzles.",
        "meeting": "Mondays 2:30 - 4:30 PM",
        "location" : "Room 404",
        "moderator": "Mr. Gabuya",
        "members": 16
    },
    "Science Club": {
        "description": "Hands-on experiments and field trips.",
        "meeting": "Tuesdays (3:00pm - 4:00pm), Fridays (2:00pm - 3:00pm)",
        "location": "Room 404",
        "moderator": "Ms. Jameelyn Maramag",
        "members": 18
    },
    "Social Science Club": {
        "description": "Discussions, projects, and community research.",
        "meeting": "Tuesdays, Thursdays, 3:00 - 4:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 21
    },
    "COCC Club": {
        "description": "Cadet Officer Candidate Course (COCC). Discipline training and Body endurance.",
        "meeting": "Wednesdays, 2:30 - 4:30 PM",
        "location": "Fourth Floor, Quadrangle",
        "moderator": "SSgt Jemima David, PA (Res)",
        "members": 24
    },
    "Glee Club": {
        "description": "Vocal performances and choir practice.",
        "meeting": "Monday, Friday, 3:00 - 4:30 PM",
        "location": "HS Music Room",
        "moderator": "Sir. Denver Martin",
        "members": 28
    },
    "Volleyball Varsity": {
        "description": "Competitive volleyball team training and matches.",
        "meeting": "Wednesday, 3:00 - 4:00 PM",
        "location": "Quadrangle",
        "moderator": "Coach Ramirez",
        "members": 23
    },
    "Basketball Varsity": {
        "description": "Competitive basketball team training and matches.",
        "meeting": "Monday, 3:00 - 5:00 PM",
        "location": "Quadrangle",
        "moderator": "Mr. Ruiz",
        "members": 16
    },
}


def ClubReceipt(event=None):
    selected = document.getElementById('ClubSelection').value #calls from the index.html select tag, gets the value of the selected option
    info = ClubInfo.get(selected) #looks up the selected club in the ClubInfo dictionary, retrieves its information. Kind of works as print(thisdict[hi])

    if info: #if info exists (i.e., the selected club is found in the dictionary)
        receipt = f"""
            <h2>{selected}</h2>
            <p><strong>Description:</strong> {info['description']}</p>
            <p><strong>Meeting:</strong> {info['meeting']}</p>
            <p><strong>Location:</strong> {info['location']}</p>
            <p><strong>Moderator:</strong> {info['moderator']}</p>
            <p><strong>Number of Members:</strong> {info['members']}</p>
        """
        #then display the formatted receipt with club details gottenfrom the clubselection variable.
        #as said, kind of works as print(f"{thisdict['hi']}"), peep the {info['description']} part.
        #basically saying that from info, which is selected club info, it will get the description key's value.
    else:
        receipt = f"<p>No information found for &quot;{selected}&quot;.</p>"

        #if else then display this

    document.getElementById('output').innerHTML = receipt
    # places the def clubreceipt into the output div in HTML, actually physically showing it.
