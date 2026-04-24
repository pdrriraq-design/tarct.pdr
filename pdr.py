import cv2

# تحميل ملف التصنيف الجاهز لتمييز الوجوه
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# تشغيل كاميرا الويب
cap = cv2.VideoCapture(0)

print("جاري تشغيل النظام... اضغط 'q' للخروج")

while True:
    # قراءة الإطار من الكاميرا
    ret, frame = cap.read()
    if not ret:
        break

    # تحويل الصورة للون الرمادي (يسهل معالجتها برمجياً)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # البحث عن الوجوه في الإطار
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5, minSize=(30, 30))

    for (x, y, w, h) in faces:
        # حساب نقطة المنتصف للوجه لرسم "علامة التهديد"
        center_x, center_y = x + w // 2, y + h // 2
        
        # 1. رسم المربع الأحمر حول الوجه
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
        
        # 2. رسم علامة التصويب (Crosshair) في المنتصف
        length = 20
        # خط أفقي
        cv2.line(frame, (center_x - length, center_y), (center_x + length, center_y), (0, 0, 255), 2)
        # خط عمودي
        cv2.line(frame, (center_x, center_y - length), (center_x, center_y + length), (0, 0, 255), 2)
        
        # إضافة نص "TARGET LOCKED" فوق الوجه
        cv2.putText(frame, "TARGET LOCKED", (x, y - 10), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    # عرض النتيجة في واجهة رسومية
    cv2.imshow('Targeting System - AI', frame)

    # الخروج عند الضغط على مفتاح 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# إغلاق الكاميرا والنوافذ
cap.release()
cv2.destroyAllWindows()
