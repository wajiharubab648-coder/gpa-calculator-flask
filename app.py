from flask import Flask, render_template, request

app = Flask(__name__)

def get_grade_point(marks):
    if marks >= 85: return 4.0
    elif marks >= 75: return 3.5
    elif marks >= 65: return 3.0
    elif marks >= 50: return 2.0
    else: return 0.0

# Final Grade calculate karne ke liye function
def get_letter_grade(gpa):
    if gpa >= 3.7: return "A+"
    elif gpa >= 3.5: return "A"
    elif gpa >= 3.0: return "B"
    elif gpa >= 2.5: return "C"
    elif gpa >= 2.0: return "D"
    else: return "F"

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        marks_list = request.form.getlist('marks[]')
        credits_list = request.form.getlist('credit[]')
        
        total_points = 0
        total_credits = 0
        obtained_marks = 0
        
        for m, c in zip(marks_list, credits_list):
            if m and c:
                m_val = float(m)
                c_val = float(c)
                gp = get_grade_point(m_val)
                total_points += (gp * c_val)
                total_credits += c_val
                obtained_marks += m_val

        if total_credits > 0:
            final_gpa = round(total_points / total_credits, 2)
            result = {
                "gpa": final_gpa,
                "total_marks": obtained_marks,
                "total_subjects": len(marks_list),
                "grade": get_letter_grade(final_gpa)
            }
            
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)