import numpy as np
import os
from PIL import Image
from sklearn.model_selection import train_test_split
from keras.utils import to_categorical
from keras.models import Sequential
from keras.layers import Conv2D, MaxPool2D, Dense, Flatten, Dropout
import matplotlib.pyplot as plt

data = []
labels = []
classes = 5
# Lay duong dan tuyet doi cua thu muc chua file script nay
cur_path = os.path.dirname(os.path.abspath(__file__))

print("Dang tai du lieu...")
for i in range(classes):
    path = os.path.join(cur_path, 'Train', str(i))
    if not os.path.exists(path): continue
    images = os.listdir(path)
    for img_name in images:
        try:
            image = Image.open(os.path.join(path, img_name)).convert('RGB')
            image = image.resize((30, 30))
            image = np.array(image)
            data.append(image)
            labels.append(i)
        except:
            pass

data = np.array(data)
labels = np.array(labels)
data = data.astype('float32') / 255.0

X_train, X_test, y_train, y_test = train_test_split(data, labels, test_size=0.2, random_state=42)
y_train = to_categorical(y_train, 5)
y_test = to_categorical(y_test, 5)

# CNN Model
model = Sequential()
model.add(Conv2D(32, (3, 3), activation='relu', input_shape=(30, 30, 3)))
model.add(Conv2D(32, (3, 3), activation='relu'))
model.add(MaxPool2D(pool_size=(2, 2)))
model.add(Dropout(0.25))

model.add(Conv2D(64, (3, 3), activation='relu'))
model.add(Conv2D(64, (3, 3), activation='relu'))
model.add(MaxPool2D(pool_size=(2, 2)))
model.add(Dropout(0.25))

model.add(Flatten())
model.add(Dense(256, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(5, activation='softmax'))

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

epochs = 35
print("Bat dau huan luyen voi du lieu da duoc cai thien...")
model.fit(X_train, y_train, batch_size=32, epochs=epochs, validation_data=(X_test, y_test))

model.save("my_model.h5")
print("Hoan thanh! Hay mo gui.py de kiem tra.")
