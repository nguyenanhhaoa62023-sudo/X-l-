import tkinter as tk
from tkinter import filedialog
from tkinter import *
from PIL import ImageTk, Image
import numpy as np
import os
from keras.models import load_model

# Lay duong dan tuyet doi cua thu muc chua file script nay
cur_path = os.path.dirname(os.path.abspath(__file__))

# Load trained model
model_path = os.path.join(cur_path, 'my_model.h5')
model = load_model(model_path)

classes = { 
    0: 'Bien toc do (Speed Limit)',
    1: 'Cam xe co gioi (No Motor Vehicle)', 
    2: 'Duong danh cho nguoi di bo (Pedestrian)', 
    3: 'Duong mot chieu (One Way)', 
    4: 'Duong hai chieu (Two Way)' 
}

top = tk.Tk()
top.geometry('800x600')
top.title('Nhan dang bien bao giao thong - De 5')
top.configure(background='#f0f0f0')

label = Label(top, background='#f0f0f0', font=('arial', 15, 'bold'))
sign_image = Label(top)

def classify(file_path):
    image = Image.open(file_path)
    image = image.convert('RGB') # Dam bao anh 3 kenh mau
    image = image.resize((30, 30))
    image = np.array(image)
    
    # --- CHUAN HOA GIONG LUC TRAIN ---
    image = image.astype('float32') / 255.0
    # ---------------------------------
    
    image = np.expand_dims(image, axis=0)
    
    # Predict
    pred_probs = model.predict([image])[0]
    pred_class = np.argmax(pred_probs)
    sign = classes[pred_class]
    
    print(f"Ket qua: {sign} | Confidence: {pred_probs[pred_class]:.2f}")
    label.configure(foreground='#011627', text=sign)

def upload_image():
    try:
        file_path = filedialog.askopenfilename()
        uploaded = Image.open(file_path)
        uploaded.thumbnail(((top.winfo_width()/2.25), (top.winfo_height()/2.25)))
        im = ImageTk.PhotoImage(uploaded)
        
        sign_image.configure(image=im)
        sign_image.image = im
        label.configure(text='')
        
        # Show classify button
        classify_b = Button(top, text="Nhan dang", command=lambda: classify(file_path), padx=10, pady=5)
        classify_b.configure(background='#364156', foreground='white', font=('arial', 10, 'bold'))
        classify_b.place(relx=0.79, rely=0.46)
    except:
        pass

upload = Button(top, text="Tai anh len", command=upload_image, padx=10, pady=5)
upload.configure(background='#364156', foreground='white', font=('arial', 10, 'bold'))

upload.pack(side=BOTTOM, pady=50)
sign_image.pack(side=BOTTOM, expand=True)
label.pack(side=BOTTOM, expand=True)

heading = Label(top, text="NHAN DANG BIEN BAO GIAO THONG", pady=20, font=('arial', 20, 'bold'))
heading.configure(background='#f0f0f0', foreground='#364156')
heading.pack()

top.mainloop()
