from flask import Flask,render_template,redirect,request 
from supabase import create_client, Client 
url='https://pxomjkblsslqhqdrytgt.supabase.co' 
key='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InB4b21qa2Jsc3NscWhxZHJ5dGd0Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ5MjI3MjYsImV4cCI6MjA3MDQ5ODcyNn0.dBj_Ed4jnGiz0aKugH3uCHvDkxfTpVVAX2bD9U7O5rE' 
supabase: Client = create_client(url, key) 
app = Flask(__name__)
@app.route('/') 
def index(): 
    data = supabase.table('departments').select('*').execute() 
    departments = data.data 
    return render_template("index.html", departments=departments) 
@app.route('/add_department', methods=['POST']) 
def add_department(): 
    name = request.form['name'] 
    
     
    supabase.table('departments').insert({ 
        'name': name,  
    
}).execute() 
    return redirect('/') 
@app.route('/delete_department/<int:id>') 
def delete_departments(id): 
    supabase.table('departments').delete().eq('id', id).execute() 
    return redirect('/') 
 
@app.route('/edit_department/<int:id>',methods=['GET']) 
def edit_department(id): 
    department = supabase.table('departments').select('*').eq('id',id).single().execute().data 
    return render_template("edit.html", department=department) 
 
@app.route('/update_department/<int:id>', methods=['POST']) 
def update_student(id): 
    name = request.form['name'] 
    supabase.table('departments').update({ 
        'name': name, 
      
    }).eq('id', id).execute() 
    return redirect('/') 


if __name__ == "__main__": 
    app.run(debug=True) 