#Sukhman Kahlon
#July 26, 2026
#Sheridan College 991550833
#IT Ticket Generator v1.0
import tkinter as tk
from tkinter import messagebox
class ITGen(tk.Tk):
    def __init__(self):
        
        self.tk=tk.Tk()
        self.title('IT Ticket Creation')#tkinter window title
        self.geometry('400x350')#pre defined window dimensions

        self.label1 = tk.Label(text='Welcome to the IT Ticker Creator',font=('','15'))#welcome label
        self.label1.pack(padx=10,pady=5) 

        self.text=tk.Label(text='Enter Employee ID and click Find to locate Ticket')
        self.text.pack(padx=3,pady=3)

       
        self.label5 = tk.Label(text='Enter Employee ID') #user enters employee ID 
        self.label5.pack()
        self.textbox1 = tk.Text(height=1,width=8)
        self.textbox1.pack()

        self.label2 = tk.Label(text='Please describe the issue below',font=('','10'))#user describe issue
        self.label2.pack(padx=2,pady=2)

        self.textbox = tk.Text(height=5,width=30)
        self.textbox.pack(padx=5,pady=5)
        

        self.button1= tk.Button(self.tk,text='Submit Ticket',command=self.getinput)#button to submit ticket and send to getinput method
        self.button1.pack()

        self.button2 = tk.Button(text='Find',command=self.readinput)#Find button and send to readinput method
        self.button2.pack(padx=3,pady=3)
        

        self.button2 = tk.Button(text='Quit',command=self.quit)#quit to close application
        self.button2.pack(padx=3,pady=3)

    def readinput(self):
        getempid = self.textbox1.get('1.0','end-1c') #get employee ID to locate ticket
        self.locateticket(getempid)#send to locaticket method

    def locateticket(self,empid):
        
        with open('tickets.txt','r') as file: #open tickets.txt in read mode
            tickets=[]#compile tickets under employee ID if more than 1 ticket
            for line in file:
                if empid in line:
                   tickets.append(line+'\n')
            messagebox.showinfo('Employee Tickets',tickets)#display tickets in message box
        self.textbox1.delete(1.0,tk.END)#clear textbox

  
    def getinput(self): 
        getempid = self.textbox1.get('1.0','end-1c') #get employee id from text box
        getstr =self.textbox.get('1.0','end-1c') #get described issue
        self.creation(getempid,getstr) #send to creation method
        

    def creation(self,empint,getstr):
        
        ticket = f'{empint}:{getstr} \n' #create ticket string
        with open('tickets.txt','a') as file: #open tickets.txt as append, does not delete old tickets
            
            file.write(ticket)#write ticket
            file.close
        messagebox.showinfo('Ticket Creation','Ticket Created!')#popup for ticket creation          
        self.textbox1.delete(1.0,tk.END)#clear textbox
        self.textbox.delete(1.0,tk.END)#clear textbox

        

def main():
    start = ITGen()
    start.mainloop()
main()