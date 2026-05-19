#Studnet & Course Report Generator 

A python based report generation system that read data(studnet id, course id, marks) from a csv file and generate dynamic HTML reports.

##Features

-Generate studnet-wise marks reports
-generate course-wise statistics reports
-calculate:
    -total marks
    -Average marks
    -Maximum marks
-generate histogram visualization using matplotlib
-Error handling for invalid inputs
Dynamic HTML file generation


##Technologies used
-Python
-CSV Module
-Matplotlib
-HTML5


##project structure

```bash
project/
|
|--app.py
|--data.csv
|--output.html
|--histogram.png
|--README.md
```


#CSV FORMAT
```csv
Student ID,Course ID,Marks
1001,2001,56
```

##How to run

##Student Report

```bash
python app.py -s 1001
```
###Course Report
```bash
python app.py -c 2001
```

##output
-Generate `output.html`
-Generate `histogram.png` for course reports

## Example Functionalities

### Student Mode (`-s`)
- Displays all courses and marks of a student
- Calculates total marks

### Course Mode (`-c`)
- Displays:
  - Average marks
  - Maximum marks
- Generates histogram of marks distribution

---

## Author

Aquib Akhtar
