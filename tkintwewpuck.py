from controller import Robot, Camera
import tkinter as tk
from PIL import Image, ImageTk

robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Motorlar
lm = robot.getDevice('left wheel motor')
rm = robot.getDevice('right wheel motor')
lm.setPosition(float('inf'))
rm.setPosition(float('inf'))
lm.setVelocity(0)
rm.setVelocity(0)

s = 3

# Kamera
camera = robot.getDevice('camera')
camera.enable(timestep)  # çözünürlüğü Webots sahnesinden ayarladık

# Tkinter penceresi
root = tk.Tk()
root.title("Webots Robot Kontrol ve Kamera")
root.geometry("900x500")

cam_label = tk.Label(root)
cam_label.grid(row=0, column=3, rowspan=3, padx=10, pady=10)

# Hareket fonksiyonları
def tust(): lm.setVelocity(s); rm.setVelocity(s)
def talt(): lm.setVelocity(-s); rm.setVelocity(-s)
def tsol(): lm.setVelocity(s); rm.setVelocity(-s)
def tsag(): lm.setVelocity(-s); rm.setVelocity(s)
def azl(): global s; s=max(0,s-0.3); print(f"Hız azaltıldı: {s}")
def art(): global s; s+=0.3; print(f"Hız artırıldı: {s}")

# Butonlar
btn_up = tk.Button(root, text="Yukarı", width=10, height=3, command=tust)
btn_down = tk.Button(root, text="Aşağı", width=10, height=3, command=talt)
btn_left = tk.Button(root, text="Sol", width=10, height=3, command=tsol)
btn_right = tk.Button(root, text="Sağ", width=10, height=3, command=tsag)
az = tk.Button(root, text="Hızı Azalt", width=10, height=3, command=azl)
art_btn = tk.Button(root, text="Hızı Artır", width=10, height=3, command=art)

az.grid(row=0, column=0, padx=5, pady=5)
art_btn.grid(row=0, column=1, padx=5, pady=5)
btn_up.grid(row=0, column=2, padx=5, pady=5)
btn_left.grid(row=1, column=0, padx=5, pady=5)
btn_right.grid(row=1, column=2, padx=5, pady=5)
btn_down.grid(row=2, column=1, padx=5, pady=5)

# Kamera güncelleme
def update_camera():
    if robot.step(timestep) != -1:
        width = camera.getWidth()
        height = camera.getHeight()
        img = Image.frombytes('RGB', (width, height), camera.getImage(), 'raw', 'RGB')
        img = img.resize((320, 240))
        imgtk = ImageTk.PhotoImage(image=img)
        cam_label.imgtk = imgtk
        cam_label.config(image=imgtk)
        root.after(timestep, update_camera)

root.after(timestep, update_camera)
root.mainloop()
