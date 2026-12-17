from fastapi import FastAPI
import psycopg2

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
@app.get('/students')

def get_all_students():
    # cursor is the object which excecutes the query
    cursor = connection.cursor()
    
    cursor.execute('SELECT * FROM students') # It will excecute the SQL Query
    rows = cursor.fetchall()  # IT fetches the details in the rows
    
    print(rows) # It will be in List of tuples due to which the data can't be changed

    # Convert the data into List of Dictionaries 

    result = []
    for row in rows:
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
        
    return result    