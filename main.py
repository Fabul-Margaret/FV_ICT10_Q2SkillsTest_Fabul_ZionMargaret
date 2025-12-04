from pyscript import document, display

# Dictionary of clubs and their details
clubs_sec = {
    "Social Science Club": {
        'Description': 'A club for students who enjoy Social Sciences',
        'Meeting Time': 'Every Tuesday and Thursday at 3 PM',
        'Location': 'Room 410',
        'Advisor': 'Mr. Lim',
        'Number of Members': '25',
        'Category': 'Academic Club'
    },
    "Science Club": {
        'Description': 'A club for students who enjoy Science and related activities',
        'Meeting Time': 'Every Tuesday and Friday at 3 PM',
        'Location': 'Room 406',
        'Advisor': 'Ms. Maramag',
        'Number of Members': '25',
        'Category': 'Academic Club'
    },
    "Communication Arts Club": {
        'Description': 'A club for students who enjoy Communication Arts and related activities',
        'Meeting Time': 'Every Wednesday and Friday at 3 PM',
        'Location': 'Room 404',
        'Advisor': 'Ms. Yannis',
        'Number of Members': '25',
        'Category': 'Academic Club'
    },
    "Math Club": {
        'Description': 'A club for students who enjoy Math and related activities',
        'Meeting Time': 'Every Monday at 2 PM to 4 PM',
        'Location': 'Room 310',
        'Advisor': 'Mr. Gabuya',
        'Number of Members': '25',
        'Category': 'Academic Club'
    },
    "Volleyball Club": {
        'Description': 'A club for students who enjoy Volleyball and related activities',
        'Meeting Time': 'Every Wednesday at 3 PM to 5 PM',
        'Location': 'Quadrangle',
        'Advisor': 'Mr. Ruiz',
        'Number of Members': '25',
        'Category': 'Non-Academic Club'
    },
    "Basketball Club": {
        'Description': 'A club for students who enjoy Basketball and related activities',
        'Meeting Time': 'Every Tuesday and Thursday at 3 PM',
        'Location': 'Quadrangle',
        'Advisor': 'Mr. Ruiz',
        'Number of Members': '25',
        'Category': 'Non-Academic Club'
    }
}

# Function to display the club details
def show_description(e):
    selected_club = document.getElementById("clubs_sec").value
    club_details = clubs_sec.get(selected_club, None)

    if club_details:
        summary = f"""
            <h3>{selected_club}</h3>
            <p><strong>Description:</strong> {club_details['Description']}</p>
            <p><strong>Meeting Time:</strong> {club_details['Meeting Time']}</p>
            <p><strong>Location:</strong> {club_details['Location']}</p>
            <p><strong>Advisor:</strong> {club_details['Advisor']}</p>
            <p><strong>Number of Members:</strong> {club_details['Number of Members']}</p>
            <p><strong>Category:</strong> {club_details['Category']}</p>
        """
    else:
        summary = "<p>Please select a club to see its description.</p>"

    display(summary, target='summary', append=False)
