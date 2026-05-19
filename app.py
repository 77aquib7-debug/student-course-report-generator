import sys
import csv
import matplotlib.pyplot as plt


# for error message

def generate_error_html():
    html="""
        <!DOCTYPE html>
        <html>
            <head>
                <title>Error</title>
            </head>
            <body>
                <h1>Wrong Inputs</h1>
                <p>Something went wrong</p>
            </body>
        
        </html>
    
    
    
    """
    with open("output.html", "w") as file:
        file.write(html)

data = []

try:
    with open("data.csv", "r") as file:
        reader= csv.reader(file)
        
        next(reader) 
        for row in reader:
            data.append(row)
except FileNotFoundError:
    generate_error_html()
    sys.exit()
    
if len(sys.argv) !=3:
    generate_error_html()
    sys.exit()


option = sys.argv[1]                       
value = sys.argv[2]

if option == "-s":
    student_rows=[]
    total_marks=0
    
    for row in data:
        if row[0] == value:
            student_rows.append(row)
            total_marks+=int(row[2])
    if len(student_rows) == 0:
        generate_error_html()
        sys.exit()
     
    html="""
    <!DOCTYPE html>
    <html>
        <head>
            <title>Student Details</title>
        
        </head>
        <body>
            <h1>student Details</h1>
            
            <table border="1">
                <tr>
                    <th>Student ID</th>
                    <th>Course ID</th>
                    <th>Marks</th>
                
                </tr>
            
            
            
        
        
    
    
    
    
    
    
    """
    for row in student_rows:
        html += f"""
                    <tr>
                        <td>{row[0]}</td>
                        <td>{row[1]}</td>
                        <td>{row[2]}</td>
                    
                    </tr>
        
        
        """
    html+=f"""
                <tr>
                    <td colspan="2"><b>Total</b></td>
                    <td><b>{total_marks}</b></td>
                
                </tr>
            </table>
        
        </body>
    </html>        
            
            
                
    """    
    
    
    with open("output.html","w") as file:
        file.write(html)
        
        
        
#Course mode

elif option=="-c":
    marks=[]
    
    for row in data:
        if row[1] == value:
            marks.append(int(row[2]))
    
    if len(marks) ==0:
        generate_error_html()
        sys.exit()
        
    average_marks=sum(marks)/len(marks)                    
    maximum_marks=max(marks)
    
    plt.hist(marks)
    plt.xlabel("Marks")                    
    plt.ylabel("Frequency")                    
    plt.title(f"Marks Distribution for Course {value}")
    
    plt.savefig("histogram.png")
    plt.close()
    
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Course Details</title>
    </head>
    <body>

        <h1>Course Details</h1>

        <table border="1">
            <tr>
                <th>Average Marks</th>
                <th>Maximum Marks</th>
            </tr>

            <tr>
                <td>{average_marks}</td>
                <td>{maximum_marks}</td>
            </tr>
        </table>

        <br>
        <img src="histogram.png" alt="Histogram">

    </body>
    </html>
    """

    with open("output.html", "w") as file:
        file.write(html)
        
else:
    generate_error_html()        
    
    
                        
                               