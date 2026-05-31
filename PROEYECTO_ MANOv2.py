from email import message
from re import I
from tkinter import *
from tkinter import messagebox
import tkinter
import serial
import sys
import cv2
import time
import HandTrackingModule as htm

Rpi= serial.Serial(port = "COM6", baudrate=115200)
try:
    Rpi.Open()
    print("Conectado")
except:
 #   Rpi.close()
    if(Rpi.isOpen()):
        print("Conectado")
    else:
        print("No conectado")
global D1,D2,D3,D4,D5
D1=""
D2=""
D3=""
D4=""
D5=""
main = Tk()  ## pagina principal 
def boton():
    global D1,D2,D3,D4,D5
    if (Rpi.isOpen()):
        dt=Rpi.readline() #Esto se recibe en bytes.
        Dt_s = dt.decode('UTF-8') #Conversión de Byte a String
        if (Dt_s[0]=="&"):
            D1=Dt_s[1:-1]
            D1=int(D1)
            print(D1)
        if (Dt_s[0]=="$"):
            D2=(Dt_s[1:-1])
            D2=int(D2)
            print(D2)
        if (Dt_s[0]=="%"):
            D3=(Dt_s[1:-1])
            D3=int(D3)
            print(D3)
        if (Dt_s[0]=="*"):
            D4=(Dt_s[1:-1])
            D4=int(D4)
            print(D4)
        if (Dt_s[0]=="-"):
            D5=(Dt_s[1:-1])
            D5=int(D5)
            print(D5)
    if D1 ==1:
        BO0.configure(bg="yellow")
    if D2 ==1:
        BO1.configure(bg="yellow")
    if D3 ==1:
        BO2.configure(bg="yellow")
    if D4 ==1:
        BO3.configure(bg="yellow")
    if D5 ==1:
        BO4.configure(bg="yellow")
    if D1 ==1 and D2 ==1:
        BO5.configure(bg="yellow")
    if D3 ==1 and D4==1:
        BO6.configure(bg="yellow")
    if D1==1 and D5==1:
        BO7.configure(bg="yellow")
    if D1==3 and D5==1:
        BO8.configure(bg="yellow")
    if D4==1 and D2==1:
        BO9.configure(bg="yellow")
##
##    if D1 ==0:
##        BO0.configure(bg="black")
##    if D2 ==0:
##        BO1.configure(bg="black")
##    if D3 ==0:
##        BO2.configure(bg="black")
##    if D4 ==0:
##        BO3.configure(bg="black")
##    if D5 ==0:
##        BO4.configure(bg="black")
##    if D1 ==0 and D2 ==0:
##        BO5.configure(bg="black")
##    if D3 ==0 and D4==0:
##        BO6.configure(bg="black")
##    if D1==0 and D5==0:
##        BO7.configure(bg="black")
##    if D1==0 and D5==0:
##        BO8.configure(bg="black")
##    if D4==0 and D2==0:
##        BO9.configure(bg="black")
    time.sleep(3)

def reiniciar():
    BO0.configure(bg="black")
    BO1.configure(bg="black")
    BO2.configure(bg="black")
    BO3.configure(bg="black")
    BO4.configure(bg="black")
    BO5.configure(bg="black")
    BO6.configure(bg="black")
    BO7.configure(bg="black")
    BO8.configure(bg="black")
    BO9.configure(bg="black")
    

def Det_Mano():
    global D1,D2,D3,D4,D5
    wCam, hCam = 640, 480

    cap = cv2.VideoCapture(0)
    cap.set(3, wCam)
    cap.set(4, hCam)
    pTime = 0

    detector = htm.handDetector(detectionCon=0.75)

    tipIds = [4, 8, 12, 16, 20]
    while True:
        success, img = cap.read()
        img = detector.findHands(img)
        lmList = detector.findPosition(img, draw=False)
        if len(lmList) != 0:
            fingers = []

            if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)

            for id in range(1, 5):
                if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

            if D1 == 1:
                cv2.circle(img, (lmList[4][1], lmList[4][2]),
                       10, (255, 0, 255), cv2.FILLED)
            if D2 == 1:
                cv2.circle(img, (lmList[8][1], lmList[8][2]),
                       10, (255, 0, 255), cv2.FILLED)
            if D3 == 1:
                cv2.circle(img, (lmList[12][1], lmList[12][2]),
                       10, (255, 0, 255), cv2.FILLED)
            if D4 == 1:
                cv2.circle(img, (lmList[16][1], lmList[16][2]),
                       10, (255, 0, 255), cv2.FILLED)
            if D5 == 1:
                cv2.circle(img, (lmList[20][1], lmList[20][2]),
                       10, (255, 0, 255), cv2.FILLED)

            if fingers[0] == 0 and D1 == 1:
                cv2.circle(img, (lmList[4][1], lmList[4][2]),
                       10, (0, 255, 0), cv2.FILLED)
                D1=0
            if fingers[1] == 0 and D2 == 1:
                cv2.circle(img, (lmList[8][1], lmList[8][2]),
                       10, (0, 255, 0), cv2.FILLED)   
                D2=0
            if fingers[2] == 0 and D3 == 1:
                cv2.circle(img, (lmList[12][1], lmList[12][2]),
                       10, (0, 255, 0), cv2.FILLED)
                D3=0
            if fingers[3] == 0 and D4 == 1:
                cv2.circle(img, (lmList[16][1], lmList[16][2]),
                       10, (0, 255, 0), cv2.FILLED)
                D4=0
            if fingers[4] == 0 and D5 == 1:
                cv2.circle(img, (lmList[20][1], lmList[20][2]),
                       10, (0, 255, 0), cv2.FILLED)
                D5=0
            
                
        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(img, f'Fps: {int(fps)}', (30, 40), cv2.FONT_HERSHEY_COMPLEX_SMALL, 1, (255, 0, 0), 2)

        cv2.imshow("Img", img)
        cv2.waitKey(1)
    
       

main.geometry("1366x768")
main.title("MANO ROBÓTICA")
imagen=PhotoImage(file="fondo.png")
fondo=Label(image=imagen)
fondo.place(x=0,y=0,relwidth=1, relheight=1)
#main.resizable(0,0)
large_font = ('Times',48)
small_font = ('Times',26)
ysmall_font =('Times',20)
xsmall_font = ('Times',18)
zsmall_font=('Times',16)


BO0 = Button(main, text="PULGAR", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO0.place(x=426, y=243)
BO0.configure(height=2
              , width=20)
BO1 = Button(main, text="INDICE", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO1.place(x=661, y=243)
BO1.configure(height=2
              , width=20)
BO2 = Button(main, text="DEDO MEDIO", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO2.place(x=899, y=243)
BO2.configure(height=2
              , width=20)
BO3 = Button(main, text="ANULAR", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO3.place(x=542, y=333)
BO3.configure(height=2
              , width=20)
BO4 = Button(main, text="MEÑIQUE",bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO4.place(x=797, y=333)
BO4.configure(height=2
              , width=20)

BO5 = Button(main, text="MOVIMIENTO 1", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO5.place(x=425, y=554)
BO5.configure(height=2
              , width=20)
BO6 = Button(main, text="MOVIMIENTO 2", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO6.place(x=660, y=554)
BO6.configure(height=2
              , width=20)
BO7 = Button(main, text="MOVIMIENTO 3", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO7.place(x=898, y=554)
BO7.configure(height=2
              , width=20)
BO8 = Button(main, text="MOVIMIENTO 4", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO8.place(x=541, y=644)
BO8.configure(height=2
              , width=20)
BO9 = Button(main, text="MOVIMIENTO 5", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow")
BO9.place(x=796, y=644)
BO9.configure(height=2
              , width=20)

BO10 = Button(main, text="CAMARA", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow",command=Det_Mano)
BO10.place(x=1131, y=315)
BO10.configure(height=2
              , width=20)

BO11 = Button(main, text="DETECTAR MOVS", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow",command=boton)
BO11.place(x=1131, y=428)
BO11.configure(height=2
              , width=20)
BO12 = Button(main, text="REINICIAR MOVS", bg="black",fg="white", font=(small_font,10), state="normal", border=0, activebackground="yellow",command=reiniciar)
BO12.place(x=1131, y=542)
BO12.configure(height=2
              , width=20)

##BOV = Button(main, text="Volver", bg="#3EA4C0",fg="black", font=(small_font,10), state="normal")
##BOV.place(x=152, y=550)


main.mainloop()
