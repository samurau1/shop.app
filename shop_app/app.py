from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect("shop.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def index():

    conn = get_db()

    products = conn.execute("SELECT * FROM products").fetchall()

    conn.close()

    return render_template("index.html", products=products)

@app.route("/add", methods=["GET", "POST"])
def add_product():

    if request.method == "POST":

        name = request.form["name"]
        price = (request.form["price"])

        conn = get_db()

        conn.execute(
            "INSERT INTO products (name, price) VALUES (?, ?)",
            (name, price)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add_product.html")


@app.route('/delete/<int:id>')
def delete_product(id):
    conn = get_db()

    conn.execute('delete from products where id=?', (id,))
    conn.commit()
    conn.close()
    

    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_product(id):
    conn = get_db()
    
    if request.method == 'POST':
        name = request.form["name"]
        price = int(request.form["price"])
        
        conn.execute(
            'update products set name=?, price=? where id=?', (name, price, id)
        )

        conn.commit()
        conn.close()
        return redirect('/')
    
    else:
        product = conn.execute(
            'select * from products where id=?', (id,)
        ).fetchone()
        conn.close()
        
    return render_template('edit_product.html', product=product)


if __name__ == "__main__":
    app.run()