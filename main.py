from tkinter import *
from PIL import Image,ImageTk
import random
from tkinter import messagebox
import json

# generate password
def gen_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '"', '#', '$', '%', '&']

    nr_letters = random.randint(8,10)
    nr_numbers = random.randint(2,4)
    nr_symbols = random.randint(2,4)

    password_list = []
    for char in range(nr_letters):
        password_list.append(random.choice(letters))

    for char in range(nr_numbers):
        password_list += random.choice(numbers)

    for char in range(nr_symbols):
        password_list += random.choice(symbols)
    
    random.shuffle(password_list)

    password = ""
    for char in password_list:
        password += char

    # populate password in input field
    password_input.insert(0,password)

# save password
def save():
    website = website_input.get()
    email = email_input.get()
    password = password_input.get()

    new_data = {
        website:{
            "email":email,
            "password":password
        }
    }
    # checks if any entry is empty
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="oops",message="You have left some empty fields")
    else:
        try:
            with open("Projects/TkinterPasswordManager/data.json","r") as file:
                data = json.load(file)
        except FileNotFoundError, json.JSONDecodeError:
            data = {}
            with open("Projects/TkinterPasswordManager/data.json", "w") as file:
                json.dump(new_data,file,indent=4)
        else:
            data.update(new_data)

            with open("Projects/TkinterPasswordManager/data.json", "w") as file:
                json.dump(data,file,indent=4)
        finally:
            website_input.delete(0,END)
            password_input.delete(0,END)

# FIND PASSWORD
def find_password():
    website = website_input.get()

    try:
        with open("Projects/TkinterPasswordManager/data.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error", message="No Data file exists")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]

            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error", message=f"No details for {website} exists")

# ------------------------------ UI Setup -----------------------------------#
screen = Tk()
screen.title("🔐 Password Manager")
screen.config(padx=60, pady=40, bg="#f7f5dd")

# --- Canvas Logo --- #
canvas = Canvas(width=200, height=200, bg="#f7f5dd", highlightthickness=0)
image = Image.open("Projects/TkinterPasswordManager/image.jpeg")
image = image.resize((180, 180))
final_image = ImageTk.PhotoImage(image)
canvas.create_image(100, 100, image=final_image)
canvas.grid(row=0, column=1)

# --- Labels --- #
Label(text="Website:", bg="#f7f5dd", font=("Arial", 12, "bold")).grid(row=1, column=0, pady=5)
Label(text="Email/Username:", bg="#f7f5dd", font=("Arial", 12, "bold")).grid(row=2, column=0, pady=5)
Label(text="Password:", bg="#f7f5dd", font=("Arial", 12, "bold")).grid(row=3, column=0, pady=5)

# --- Entries --- #
website_input = Entry(width=21, font=("Arial", 11))
website_input.grid(row=1, column=1, pady=5)
website_input.focus()

email_input = Entry(width=35, font=("Arial", 11))
email_input.grid(row=2, column=1, columnspan=2, pady=5)
email_input.insert(0, "abc@gmail.com")

password_input = Entry(width=21, font=("Arial", 11))
password_input.grid(row=3, column=1, pady=5)

# --- Buttons --- #
Button(
    text="Search",
    width=15,
    bg="#9bdeac",
    fg="white",
    borderwidth=0,
    relief="flat",
    font=("Arial", 10, "bold"),
    command=find_password
).grid(row=1, column=2, pady=5)

Button(
    text="Generate Password",
    width=18,
    bg="#e2979c",
    fg="white",
    borderwidth=0,
    relief="flat",
    font=("Arial", 10, "bold"),
    command=gen_password
).grid(row=3, column=2, pady=5)

Button(
    text="Add",
    width=36,
    bg="#e7305b",
    fg="white",
    borderwidth=0,
    relief="flat",
    font=("Arial", 11, "bold"),
    command=save
).grid(row=4, column=1, columnspan=2, pady=10)

screen.mainloop()