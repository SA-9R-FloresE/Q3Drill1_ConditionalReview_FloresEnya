from pyscript import document

def compute_average(event):
    score1 = float(document.getElementById("score1").value)
    score2 = float(document.getElementById("score2").value)

    average = (score1 + score2) / 2

    if average >= 90:
        result = "Wow! I have to congratulate you for HONORS."
    elif average >= 80:
        result = "Great! You passed & excelled."
    elif average >= 75:
        result = "You have passed."
    else:
        result = "Failed. Better luck next time."

    document.getElementById("average").innerText = str(round(average, 2))
    document.getElementById("result").innerText = result
