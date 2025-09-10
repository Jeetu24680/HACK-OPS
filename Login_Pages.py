import sqlite3,bcrypt,time,Hash_Pass
#### ENVIRONMENT TO STORE PASSWORDS

conn=sqlite3.connect("Userdata.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS userdata (username TEXT UNIQUE , password TEXT )")

### BRANCHING FOR CREATE OR LOGIN

def login():
    attempt = input("Enter User ID or User Name to login \nUsername: ").strip()
    psw = Hash_Pass.get_masked_password().encode("UTF-8")
    cursor.execute("SELECT password FROM userdata WHERE username = ?", (attempt,))
    row = cursor.fetchone()
    if row and bcrypt.checkpw(psw, row[0]):
        print("Logged in successfully")
    else:
        print("Login failed credentials wrong!")
while True:
    new = str(input("Enter 'Login' if you have an account or enter 'Create' if you want to create a new account \n")).lower().strip()
    if new=='create':
    ##### TO CREATE
        try:
            userid=str(input("Enter username: ")).strip()
            password=Hash_Pass.get_masked_password().encode("UTF-8")
            # password = Hash_Pass.get_masked_password()
            hashed=bcrypt.hashpw(password,bcrypt.gensalt())
            cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (userid, hashed))
            # cursor.execute("INSERT INTO userdata (username, password) VALUES (?, ?)", (userid, password))
            conn.commit()
        except sqlite3.IntegrityError:
            print("Username already exists")
        time.sleep(1)
        break
    elif new=='login':
        break
    else:
        print("Invalid input")
if __name__ == "__main__":
    login()
