from pyscript import document

def Average(event):

    #Get the values from the first and second input box
    num1 = int(document.getElementById("num1").value)
    num2 = int(document.getElementById("num2").value)

    #Ensure that the two values given are within the valid range (0 - 100)
    if (0 <= num1 <= 100 and 0 <= num2 <= 100):
        document.getElementById("result").innerText = "Enter your grade between 0 and 100."
        document.getElementById("remark").innerText = ""
    
    #Compute for the average
    result = (num1 + num2) / 2
    #Display the computed average
    document.getElementById("result").innerText = f"Average: {result}"

    #Check if the average is a passing grade
    if (result >= 75):
        document.getElementById("remark").innerText = "You have passed!"
    
    #If the computed average is less than 75, the grade is considered failing
    else:
        document.getElementById("remark").innerText = "You have failed."