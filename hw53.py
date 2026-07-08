from tkinter import * 
from tkinter import messagebox 


root=Tk()
root.title("Secure Encryption & Decryption Application")
root.geometry("100x100")
root.config(bg="blue")

encryption_key = ' '
message_to_encrypt = ' '
message_to_decrypt = ' '

global_home_window = ' '
global_enc_window = ' '
global_dec_window = ' '
global_filename_entry =' '
global_message_text = ' '
global_display_text = ' '

def saveData():
    global global_filename_entry 
    global global_message_text 
    global global_key
    
    if not filename.endswith(".txt"):
        filename += "text "
        

def startEncryption():
    global global_home_window, global_enc_window
    global global_filename_entry, global_message_text
    
    global_enc_window_label=Label(global_enc_window, text="Enter Filename", font=("Arial", 12), bg="blue")
    global_enc_window_label.pack(pady=7)
    global_filename_entry = tk.Entry(global_enc_window, font=("Arial", 12), width=30)
    global_filename_entry.pack(pady=5)
    
    global_message_text = Text(global_enc_window, height=10, width=50, font=("Arial", 12))
    global_message_text.pack(pady=5)
    
    global_enc_window_btn=Button(global_enc_window, text="Create & Encrypt", command=saveData, font=("Arial", 12), bg="#white", fg="white").pack(pady=20)
    global_enc_window_btn.pack(pady=8)

def startDecryption():
    global global_home_window
    global global_dec_window
    global global_display_text
    
    global_dec_window_label=Label(global_dec_window, text="Decrypted Message:", font=("Arial", 12), bg="blue")
    global_dec_window_label.pack(pady10)
    
    global_display_text = Text(global_dec_window, height=10, width=50, font=("Arial", 12))
    global_display_text.pack(pady=5)
    
def chooseAndDecryptFile():
    global global_display_text
    global global_key
    
    file_path = filedialog.askopenfilename(title="Select Encrypted File")
    
    if file_path:
        try:
            with open(file_path, "r") as file:
                hex_data = file.read()
                
            encrypted_token = bytes.fromhex(hex_data)
            
            
        except Exception:
            messagebox.showerror("Decryption Error", "Failed to decrypt! Ensure the file and encryption keys are correct.")

def goBack(current_window):
    global global_home_window
    current_window.destroy()
    global_home_window.deiconify()

Label(root, text="Security Application", font=("Arial", 18, "bold"), fg="white", bg="#2c3e50").pack(pady=40)

btn_encrypt = Button(root, text="Start Encryption", command=startEncryption, font=("Arial", 14), width=20, bg="#1abc9c", fg="white")
btn_encrypt.pack(pady=10)

btn_decrypt = Button(root, text="Start Decryption", command=startDecryption, font=("Arial", 14), width=20, bg="#3498db", fg="white")
btn_decrypt.pack(pady=10)

root.mainloop()