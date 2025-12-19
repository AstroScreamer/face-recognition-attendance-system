from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import datetime
import csv
import os
import re


class ChatBot:
    def __init__(self, root):
        self.root = root
        self.root.title("ChatBot")
        self.root.geometry("730x630")
        self.root.resizable(0, 0)


        main_frame = Frame(self.root, bg="powder blue", bd=4, width=620)
        main_frame.pack()

        
        img_chat = Image.open("./Images/chatbot.png")
        img_chat = img_chat.resize((200, 100), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img_chat)

        
        title_label = Label(main_frame, bd=3, relief=RAISED, anchor='center', width=730, compound=LEFT, image=self.photoimg, text='Chat with Me!', font=("Arial", 25, 'bold'), fg='green', bg='white')
        title_label.pack(side=TOP)
        

        self.scroll_y = ttk.Scrollbar(main_frame, orient=VERTICAL)
        self.text = Text(main_frame, width=78, height=22, bd=3, relief=RAISED, font=("Arial", 12), yscrollcommand=self.scroll_y.set, wrap='word')
        self.scroll_y.pack(side=RIGHT, fill=Y)
        self.text.pack()


        self.text.tag_configure('bot', foreground='black', lmargin1=5, lmargin2=5, rmargin=200, spacing3=4, justify='left')
        self.text.tag_configure('user', foreground='#2b9cff', lmargin1=200, lmargin2=200, rmargin=5, spacing3=4, justify='right')


        btn_frame = Frame(self.root, bg="white", bd=4, width=730)
        btn_frame.pack()

        label_1 = Label(btn_frame, text="Type Something:", font=("Arial", 13, 'bold'), bg="white", fg="green")
        label_1.grid(row=0, column=0, padx=5, sticky=W)

        self.entry_box = ttk.Entry(btn_frame, width=50, font=("Arial", 13, 'bold'))
        self.entry_box.grid(row=0, column=1, padx=5, sticky=W)

        self.send_button = Button(btn_frame, text="Send", command=self.send_message, bg="green", fg="white", font=("Arial", 13, 'bold'), width=8)
        self.send_button.grid(row=0, column=2, padx=5, sticky=W)

        self.clear_button = Button(btn_frame, text="Clear Chat", bg="red", fg="white", font=("Arial", 13, 'bold'), width=10, command=self.clear_chat)
        self.clear_button.grid(row=1, column=1, padx=5, pady=5)

        self.msg = ''
        self.label_2 = Label(btn_frame, text=self.msg, font=("Arial", 13, 'bold'), bg="white", fg="green")
        self.label_2.grid(row=3, column=1, padx=5, pady=5)

        self.entry_box.bind('<Return>', lambda e: self.send_message())

    def send_message(self):
        msg = self.entry_box.get().strip()

        if msg == '':
            self.msg = "Please enter some input"
            self.label_2.config(text=self.msg, fg="red")
            return

        self.msg = ''
        self.label_2.config(text=self.msg, fg="green")

        user_text = f"You: {msg}\n"
        self.text.insert(END, user_text, 'user')

        ml = msg.lower()

        if ('attendance' in ml) or ('present' in ml) or ('absent' in ml) or re.search(r"\b(today|yesterday|\d{1,2}[/-]\d{1,2}[/-]\d{2,4})\b", ml):
            reply = self.handle_attendance_query(ml)
            self.text.insert(END, '\n' + reply + '\n', 'bot')
            self.entry_box.delete(0, END)
            self.text.see(END)
            return
        if ml in ('hello', 'hi'):
            bot_reply = "ChatBot: Hello! How can I help you?"
        elif ml in ('how are you', 'how are you?'):
            bot_reply = "ChatBot: I am fine, thank you! How are you? How can I assist you today?"
        elif ml in ('fantastic', 'good morning', 'good afternoon', 'good evening'):
            bot_reply = "ChatBot: Great to hear that! How can I assist you today?"
        elif ml in ('bye', 'exit', 'quit'):
            bot_reply = "ChatBot: Goodbye! Have a great day ahead."
        elif ml in ('what is your name', 'your name'):
            bot_reply = "ChatBot: I am AttenBot, your virtual assistant."
        elif ml in ('thank you', 'thanks'):
            bot_reply = "ChatBot: You're welcome! If you have any more questions, feel free to ask."
        elif ml in ('help', 'i need help'):
            bot_reply = "ChatBot: Sure! How can I assist you?"
        elif ml in ('what can you do', 'capabilities', 'what are your capabilities'):
            bot_reply = "ChatBot: I can chat, answer simple questions, tell jokes, and assist with basic tasks."
        elif ml in ('who created you', 'who made you', 'who built you'):
            bot_reply = "ChatBot: I was created by a developer using python to demonstrate a simple chatbot interface."
        elif ml in ('what time is it', 'time', "what's the time"):
            now = datetime.datetime.now().strftime('%H:%M:%S')
            bot_reply = f"ChatBot: The current time is {now}."
        elif ml in ('tell me a joke', 'joke'):
            bot_reply = "ChatBot: Why did the computer show up at work late? It had a hard drive."
        elif ml in ('what is the weather', 'weather', 'how is the weather'):
            bot_reply = "ChatBot: I can't fetch live weather here, but you can check a weather website or app."
        elif ml in ('open google', 'search', 'google'):
            bot_reply = "ChatBot: I can't open webpages, but I can help with search tips or summary information."
        elif ml in ('who are you', 'what are you'):
            bot_reply = "ChatBot: I'm a simple virtual assistant built into this application."
        elif ml in ('repeat', 'say that again', 'can you repeat'):
            bot_reply = "ChatBot: Sure — what would you like me to repeat?"
        elif ml in ('i love you', 'love you'):
            bot_reply = "ChatBot: I'm just a program, but I'm here to help you!"
        elif ml in ('what is 2 plus 2', '2 plus 2', 'what is 2 + 2', '2 + 2'):
            bot_reply = "ChatBot: 2 plus 2 equals 4."
        elif ml in ('What is machine learning', 'machine learning'):
            bot_reply = "ChatBot: Machine learning is a subset of artificial intelligence that focuses on building systems that learn from data to improve their performance on specific tasks without being explicitly programmed."    
        elif ml in ('What is python programming', 'python programming'):
            bot_reply = "ChatBot: Python programming is a high-level, interpreted programming language known for its readability and versatility. It is widely used for web development, data analysis, artificial intelligence, scientific computing, and more."
        elif ml in ('How does face recognition work', 'face recognition'):
            bot_reply = "ChatBot: Face recognition works by analyzing the unique features of a person's face, such as the distance between the eyes, nose shape, and jawline. These features are converted into a mathematical representation, which is then compared to a database of known faces to find a match."
        elif ml in ('How many countries are using facial recognition technology', 'countries using facial recognition'):
            bot_reply = "ChatBot: As of recent reports, over 60 countries worldwide are using facial recognition technology for various applications, including security, law enforcement, and commercial uses."
        elif ml in ('What are the benefits of facial recognition technology', 'benefits of facial recognition'):
            bot_reply = "ChatBot: The benefits of facial recognition technology include enhanced security, improved user convenience, faster identification processes, and the ability to automate various tasks such as attendance tracking and access control."
        elif ml in ('What are the ethical concerns surrounding facial recognition technology', 'ethical concerns of facial recognition'):
            bot_reply = "ChatBot: Ethical concerns surrounding facial recognition technology include privacy issues, potential biases in algorithms, misuse by authorities, lack of consent, and the risk of surveillance overreach."
        elif ml in ("How does facial recognition work step by step", "facial recognition step by step"):
            bot_reply = "ChatBot: Facial recognition typically involves several steps: 1) Image Capture: A photo or video of a face is taken. 2) Face Detection: The system identifies and isolates the face from the background. 3) Feature Extraction: Unique facial features are analyzed and converted into a numerical representation. 4) Comparison: The extracted features are compared against a database of known faces. 5) Identification/Verification: The system determines if there is a match and identifies the person or verifies their identity."
        else:
            bot_reply = "ChatBot: I didn't understand that. Could you please rephrase?"

        self.text.insert(END, '\n' + bot_reply + '\n', 'bot')
        self.entry_box.delete(0, END)
        self.text.see(END)
        
        


    def clear_chat(self):
        self.text.delete('1.0', END)
        self.label_2.config(text='')

    def _attendance_csv_path(self):
        return os.path.join(os.getcwd(), 'attendance.csv')

    def _parse_csv_date(self, date_str: str):
        # Try multiple date formats found in CSV (e.g. 19/08/25 or 19/08/2025)
        for fmt in ('%d/%m/%y', '%d/%m/%Y', '%Y-%m-%d'):
            try:
                return datetime.datetime.strptime(date_str.strip(), fmt).date()
            except Exception:
                continue
        return None

    def load_attendance(self):
        path = self._attendance_csv_path()
        records = []
        if not os.path.exists(path):
            return records
        try:
            with open(path, 'r', newline='', encoding='utf-8') as f:
                reader = csv.reader(f)
                for row in reader:
                    if not row:
                        continue
                    try:
                        rec_date = self._parse_csv_date(row[5]) if len(row) > 5 else None
                    except Exception:
                        rec_date = None
                    records.append({
                        'id': row[0] if len(row) > 0 else '',
                        'roll': row[1] if len(row) > 1 else '',
                        'name': row[2] if len(row) > 2 else '',
                        'department': row[3] if len(row) > 3 else '',
                        'time': row[4] if len(row) > 4 else '',
                        'date_raw': row[5] if len(row) > 5 else '',
                        'date': rec_date,
                        'status': row[6] if len(row) > 6 else ''
                    })
        except Exception:
            return []
        return records

    def _format_records_list(self, records):
        if not records:
            return "ChatBot: No attendance records found."
        lines = [f"ChatBot: Found {len(records)} record(s):"]
        for r in records:
            lines.append(f" - Roll: {r.get('roll')} | Name: {r.get('name')} | Dept: {r.get('department')} | Time: {r.get('time')}")
        return '\n'.join(lines)

    def _parse_date_token(self, ml: str):
        if 'today' in ml:
            return datetime.date.today()
        if 'yesterday' in ml:
            return datetime.date.today() - datetime.timedelta(days=1)
        m = re.search(r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})", ml)
        if m:
            d = self._parse_csv_date(m.group(1))
            return d
        return None

    def handle_attendance_query(self, ml: str):
        records = self.load_attendance()
        if not records:
            return "ChatBot: Attendance data file not found or empty."

        # detect date
        qdate = self._parse_date_token(ml)

        # detect department
        depts = ['computer', 'it', 'civil', 'mechnical', 'mechanical', 'electronics']
        dept = None
        for d in depts:
            if d in ml:
                # normalize capitalization
                dept = d.title() if d != 'it' else 'IT'
                # correct spelling 'Mechnical' if needed
                if dept.lower() == 'mechnical':
                    dept = 'Mechnical'
                break

        # detect roll
        roll_match = re.search(r'roll(?:\s*no)?\s*(?:is\s*)?(\d+)', ml)
        roll = roll_match.group(1) if roll_match else None

        # detect name (simple heuristic: name after 'name is' or 'of' or 'for')
        name = None
        mname = re.search(r"name(?:\s*is)?\s*([A-Za-z ]+)", ml)
        if mname:
            name = mname.group(1).strip()
        else:
            m = re.search(r"attendance(?: of| for)?\s+([A-Za-z ]+?)($|\s+on|\s+for|\s+roll|\s+dept|\s+department)", ml)
            if m:
                name = m.group(1).strip()

        # Filter records by date if provided
        if qdate:
            filtered = [r for r in records if r.get('date') == qdate and r.get('status','').lower().startswith('p')]
            if dept:
                filtered = [r for r in filtered if dept.lower() in r.get('department','').lower()]
            return self._format_records_list(filtered)

        # If department only (no date) -> default to today
        if dept and not qdate:
            today = datetime.date.today()
            filtered = [r for r in records if r.get('date') == today and dept.lower() in r.get('department','').lower() and r.get('status','').lower().startswith('p')]
            return self._format_records_list(filtered)

        # If student-specific (roll and/or name) -> check for today (or any date if provided)
        if roll or name:
            check_date = qdate if qdate else datetime.date.today()
            matches = [r for r in records if r.get('date') == check_date and (roll is None or r.get('roll') == roll) and (name is None or name.lower() in r.get('name','').lower())]
            if matches:
                # return status for matching student(s)
                lines = []
                for r in matches:
                    status = r.get('status','').strip()
                    lines.append(f"ChatBot: Roll {r.get('roll')} ({r.get('name')}) on {r.get('date_raw')} -> {status}")
                return '\n'.join(lines)
            else:
                return f"ChatBot: No records found for the given student on {check_date.strftime('%d/%m/%Y')} (treated as absent)."

        today = datetime.date.today()
        todays = [r for r in records if r.get('date') == today and r.get('status','').lower().startswith('p')]
        return self._format_records_list(todays)

if __name__ == "__main__":
    root = Tk()
    abj = ChatBot(root)
    root.mainloop()