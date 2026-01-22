from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Calculator App</title>
</head>
<body>
    <h2>Simple Calculator</h2>
    <form method="post">
        <input type="number" name="num1" required>
        <input type="number" name="num2" required><br><br>

        <button name="op" value="add">Add</button>
        <button name="op" value="sub">Subtract</button>
        <button name="op" value="mul">Multiply</button>
        <button name="op" value="div">Divide</button>
    </form>

    {% if result is not none %}
        <h3>Result: {{ result }}</h3>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None
    if request.method == "POST":
        n1 = float(request.form["num1"])
        n2 = float(request.form["num2"])
        op = request.form["op"]

        if op == "add":
            result = n1 + n2
        elif op == "sub":
            result = n1 - n2
        elif op == "mul":
            result = n1 * n2
        elif op == "div":
            result = n1 / n2 if n2 != 0 else "Cannot divide by zero"

    return render_template_string(HTML, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
