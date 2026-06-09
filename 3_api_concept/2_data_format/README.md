## Question
![](/assets/q_data_format.png)
## Response Section

ความแตกต่างของ json และ protobuf ต่างกันที่แนวคิด

json 
รูปแบบข้อมูล -> เป็น Text
คนสามารถอ่านได้
ขนาดไฟล์ -> ใหญ่กว่า protobuf
ความเร็ว Serialize ->ช้ากว่า protobuf
ความเร็ว Deserialize -> ช้ากว่า protobuf
Schema -> ไม่จำเป็น
debug -> ง่าย
เหมาะกับการทำ Rest api

Protobuf
รูปแบบข้อมูล -> เป็น binary
คนอ่านไม่ได้ด้วยตาเปล่าหรืออ่านยาก
ขนาดไฟล์ -> เล็กกว่า json
ความเร็ว Serialize ->เร็วกว่า json
ความเร็ว Deserialize -> เร็วกว่า json
debug -> ยาก
เหมาะกับการทำ Rest api -> อาจจะยัง หรือ ไม่เหมาะ

ข้อดีของ JSON
1.อ่านง่าย
2.แพร่หลาย
3.debugง่าย
4.เรียนรู้ง่าย

ข้อจำกัดของ JSON
1.ขนาดใหญ่
2.ค่าเริ่มต้นไม่มี Type Enforcement 

Protobuf ข้อดี
1.ขนาดเล็ก
2.เร็วมาก
3.รองรับ Versioning
4.Strongly Typed

ข้อเสียของ Protobuf
1.อ่านไม่ได้ด้วยตาเปล่าหรืออ่านยาก
2.ต้องมี Schema
3.Debug ยากกว่า
4.ไม่เหมาะกับ APIที่ต้องมีความยืดหยุ่น
