import mysql.connector
import datetime
import time
from time import sleep





#remember cursor.execute() #does not return anything
# cursor.fetchall() =>returns the result
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="todo"
)

def menu():
    print('-'*5 + "Welcome to TODO app." + "-"*5)
    print('1. Create a new todolist')#create new table
    print("2. Add a task")#add a row
    print("3. List all tasks")#print all rows
    print("4. Delete a task")#delete a row
    print("5. Edit a task")#modify a row
    print("6. Mark a task as done")#mark done flag = true
    print("7 Exit the program")


def display_record(value):

    print(value[0],end=' - ')
    l = len(value[1])
    print(value[1],end=' - ')
    print(value[2].strftime('%m/%d/%Y'),end=' - ')
    if value[3] == 0:
        print("❌")
    else:
        print("✅")




def main():

    if conn.is_connected():
            print("Connected to MySQL server!")
            cursor = conn.cursor()
            cursor.execute('USE todo;')

            while(True):
                menu()
                choice = int(input("Enter your choice: "))
                match (choice):
                    case 1:
                        cursor.execute('SHOW TABLES;')
                        result = cursor.fetchall()
                        if not result:
                            try:
                                cursor.execute('CREATE TABLE todolist'+
                                               '('+
                                               'tid INT AUTO_INCREMENT PRIMARY KEY,'+
                                               'task VARCHAR(100) NOT NULL,'+
                                               'created_at DATETIME DEFAULT CURRENT_TIMESTAMP,'+
                                               'is_done BOOLEAN DEFAULT FALSE'+
                                               ');')
                                conn.commit()
                                print("Todolist created successfully!")
                            except mysql.connector.Error as err:
                                print("Failed to create table: {}".format(err))

                        else:
                            print("TodoList already exists!")
                    case 2:
                        task = input("Enter task: ")

                        try:
                            cursor.execute('INSERT INTO todolist(task) VALUES(%s);',(task,) )
                            print("Task added successfully!")
                            conn.commit()
                        except mysql.connector.Error as err:
                            print("Failed to add task: {}".format(err))

                    case 3:
                        cursor.execute('SELECT * FROM todolist;')
                        records = cursor.fetchall()
                        for row in records:
                            display_record(row)
                        pass
                    case 4:
                        tid = input("Enter task id: ")#to
                        # delete
                        cursor.execute('DELETE FROM todolist WHERE tid=%s;',(tid,))
                        print("Task deleted successfully!")
                        conn.commit()

                    case 5:
                        tid = int(input("Enter task id: "))
                        task = input("Enter (Edited)task: ")
                        cursor.execute('UPDATE todolist SET task=%s WHERE tid=%s',(task,tid))
                        conn.commit()
                        print("Task updated successfully!")
                    case 6:
                        tid = int(input("Enter task id: "))
                        cursor.execute('UPDATE todolist SET is_done=True WHERE tid=%s;',(tid,))
                        conn.commit()
                        print("Task Marked as done successfully!")
                    case 7:
                        for i in range(3, 0, -1):
                            print(f"\rExiting in {i}...", end="", flush=True)
                            time.sleep(0.5)
                        exit(0)
                    case _:
                        print("Enter valid choice!")
                        sleep(1)


    else:

        print("Connection to MySQL server failed")

if __name__ == "__main__":
    main()


