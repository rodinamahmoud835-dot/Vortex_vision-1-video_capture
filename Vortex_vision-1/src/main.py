{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fmodern\fcharset0 Courier-Bold;\f1\fmodern\fcharset0 Courier;}
{\colortbl;\red255\green255\blue255;\red0\green0\blue0;\red255\green255\blue255;\red174\green176\blue183;
\red19\green20\blue21;}
{\*\expandedcolortbl;;\cssrgb\c0\c0\c0;\cssrgb\c100000\c100000\c100000;\csgenericrgb\c68235\c69020\c71765;
\csgenericrgb\c7451\c7843\c8235;}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\pard\tx560\tx1120\tx1680\tx2240\tx2800\tx3360\tx3920\tx4480\tx5040\tx5600\tx6160\tx6720\pardirnatural\partightenfactor0

\f0\b\fs26 \cf2 \cb3 import cv2\
cap = cv2.VideoCapture(0)\
cap.set(3,640)\
cap.set(4,480)\
\
record = False\
rec = None\
video_writer = None\
\
key = cv2.waitKey(1) & 0xFF\
\
success,frame = cap.read()\
to_save = cv2.VideoWriter_fourcc(*'MJPG')\
rec = cv2.VideoWriter('output.avi',to_save,10,(frame.shape[1],frame.shape[0]))\
#frame = cap.read()\
\
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)\
hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)\
rotated =cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)\
\
while True:\
    success, frame = cap.read()\
    cv2.imshow("camera", frame)\
    #gray\
    if cv2.waitKey(1) & 0xFF == ord('g'):\
        cv2.imshow('gray',gray)\
    # rotate\
    elif cv2.waitKey(1) & 0xFF == ord('r'):\
        cv2.imshow('rotated', rotated)\
    # hsv\
    elif cv2.waitKey(1) & 0xFF == ord('h'):\
        cv2.imshow('hsv', hsv)\
    #original\
    elif cv2.waitKey(1) & 0xFF == ord('x'):\
        cv2.imshow('original', frame)\
    # all together\
    elif cv2.waitKey(1) & 0xFF == ord('z'):\
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)\
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)\
        rotated = cv2.rotate(frame, cv2.ROTATE_90_CLOCKWISE)\
        cv2.imshow('rotated', rotated)\
        cv2.imshow('hsv', hsv)\
        cv2.imshow('gray', gray)\
        cv2.imshow('original', frame)\
        # save img\
    elif cv2.waitKey(1) & 0xFF == ord('c'):\
        cv2.imwrite('captured.jpg', frame)\
        print("Image saved!")\
        #save vid\
    elif cv2.waitKey(1) & 0xFF == ord('s'):\
        record = True\
        if record == True:\
            to_save.write(frame)\
\
    elif cv2.waitKey(1) & 0xFF == ord('q'):\
        break\
\
cv2.waitKey(1)
\f1\b0 \
\
\cf4 \cb5 \
\
}