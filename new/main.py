from flask import Flask , render_template , request  , redirect
import sqlite3
app = Flask(__name__) 

db = "todo.db"

def get_db_connect():
    con = sqlite3.connect(db)
    return con

@app.route('/',  methods=['GET','POST'])
def index():
    # connection 
    con = get_db_connect()
    cursor = con.cursor()

    if request.method == "POST":
        title = request.form['title']
        desc = request.form.get('description')
        cursor.execute("INSERT INTO todo (title , description) VALUES (? , ?)",(title , desc))
        con.commit()
    # see all data .........
    cursor.execute("SELECT * from todo")
    all_todos = cursor.fetchall()
    return render_template("index.html" , todos = all_todos) 
  


@app.route("/delete/<int:todo_id>")
def delete(todo_id):
    try:
        conn = get_db_connect()
        conn.execute("DELETE FROM todo WHERE id = ?", (todo_id,))
        conn.commit()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()
    return redirect("/")

 
@app.route('/update/<int:todo_id>', methods=['GET', 'POST'])
def update_todo(todo_id):
    conn = get_db_connect()
    cursor = conn.cursor()
    
    try:
        if request.method == "POST":
            # Handle update form submission
            new_title = request.form.get('newtitle' , '')
            new_desc = request.form.get('newdesc' , '')
            
            # # Validate required fields
            # if not new_title:
            #     return "Title is required", 400
            
            cursor.execute(
                "UPDATE todo SET title = ?, description = ? WHERE id = ?", 
                (new_title, new_desc, todo_id)
            )
            conn.commit()
            return redirect("/")
        
        # GET request - show edit form with current data
        cursor.execute("SELECT * FROM todo WHERE id = ?", (todo_id,))
        pre_todo = cursor.fetchone()
        
        # if not todo:
        #     return "Todo not found", 404
            
        return render_template("update.html", pre=pre_todo)
    
    except Exception as e:
        print(f"Error: {e}")
        conn.rollback()
        return "An error occurred while updating", 500
    
    finally:
        cursor.close()
        conn.close()
@app.route("/about_us")
def about():
    return render_template("about.html")
@app.route("/connect_wirh_us")
def connect_with():
    return render_template("contact.html")
  
if __name__ == '__main__':
    # Initialize database tables when starting the app
    conn = sqlite3.connect(db)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todo(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()

    
    
    app.run(debug=True, port=3000)