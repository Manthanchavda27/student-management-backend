from fastapi import FastAPI,HTTPException
import psycopg2
from pydantic import BaseModel

#GET - for getting the response from the server
#POST - sending the data to the server
#UPDATE - updating the data
#DELETE - deleting the data

app = FastAPI()

connection = psycopg2.connect(
    host = 'localhost',
    port = '5433',
    database = 'postgres',
    user = 'postgres',
    password='manthan'
)

# @app.get('/users')

# def get_users():
#     return { "message" : "Welcome" } // Dictionary

#GET All the students

class Student(BaseModel):
    id: int
    name: str
    course: str



@app.get('/students')

def get_all_students():
    # cursor is the object which excecutes the query
    cursor = connection.cursor()
    
    cursor.execute('SELECT * FROM students') # It will excecute the SQL Query
    rows = cursor.fetchall()  # IT fetches the details in the rows
    
    # print(rows) # It will be in List of tuples due to which the data can't be changed

    # Convert the data into List of Dictionaries 

    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    cursor.close()
    return result    

#Get single student
@app.get('/students/{id}')

def get_single_student(id: int):
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id=%s', (id,))
        
        row = cursor.fetchone()

        cursor.close()
        return {
            'id':row[0],
            'name':row[1],
            'course':row[2]
        }
    except:
        raise HTTPException(status_code=404, detail="ID not found") 

# POST Request
#  Create Student Record
@app.post('/students')

def create_student_record(student: Student):  # It wil take this student as an object of a class
    # print(student.id, student.name, student.course)

    try:
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students VALUES (%s, %s, %s)',(student.id, student.name, student.course))
        connection.commit()

        cursor.close()

        raise HTTPException(status_code=201, detail="Student record successfully created!")
    
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400, detail="Student Id Already exist")

#Update Student Record
@app.put('/students/{id}')

def update_student_record(id: int, student: Student):

    try:
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s',(student.id, student.name, student.course, id))
        if(cursor.rowcount == 0):
            raise HTTPException(status_code=404, detail="Id not found")
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200, detail="Record Updated Successfully")
    
    except psycopg2.IntegrityError:
        raise HTTPException(status_code=404, detail="Id Already Exist")
        

# http://127.0.0.1:8000