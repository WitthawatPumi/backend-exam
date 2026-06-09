## Question
![](/assets/q_acid.png)
## Response Section
A คือ Atomicity ความหมายคือทำครบทุกขั้นตอน หรือยกเลิกทั้งหมด
C คือ Consistency ความหมาย ข้อมูลต้องถูกต้องตามกฎของระบบเสมอ
I คือ Isolation ความหมาย Transaction แต่ละตัวไม่ควรรบกวนกัน
D คือ Durability ความหมาย Commit แล้วต้องไม่หาย

## ในความหมายของ acid ฝั่งฐานข้อมูลรับผิดชอบเรื่องใดและฝั่งแอปลิเคชั่นต้องรับผิดชอบรื่องใด

1.Atomicity ทำครบทุกขั้นตอน หรือยกเลิกทั้งหมด

1.1 Database รับผิดชอบ
ถ้า Transaction ทำไม่ครบ Database ต้อง Rollback ให้ทั้งหมดถ้าเครื่องดับหลังหักเงินบัญชีแรกแต่ก่อนเพิ่มบัญชีที่สองDatabase ต้องคืนสถานะกลับไปเหมือนเดิม

1.2Application รับผิดชอบ
Application ต้องกำหนดว่าอะไรคือ Transaction เดียวกันAppเป็นคนบอกว่างานพวกนี้ต้องสำเร็จพร้อมกัน

2.Consistency ข้อมูลต้องถูกต้องตามกฎของระบบเสมอ

2.1 Database รับผิดชอบบังคับกฎที่เกี่ยวกับข้อมูลเช่น PRIMARY KEY,FOREIGN KEY,UNIQUE,CHECK,NOT NULL

Application รับผิดชอบ 
Business Logic เช่น ลูกค้าต้องมีอายุอย่างน้อย 18 ปีถึงสมัครได้

3.Isolation 
3.1 Database รับผิดชอบ จัดการ Lock จัดการ MVCC จัดการ Concurrent Transaction เช่น User A และ User B ถอนเงินพร้อมกัน

Database ต้องป้องกันปัญหา

Dirty Read
Non-repeatable Read
Phantom Read
Lost Update

3.2 Application รับผิดชอบ 
เลือก Isolation Level

4.Durability Commit แล้วต้องไม่หาย

Database รับผิดชอบเมื่อ commit สำเร็จแล้วข้อมูลต้องกลับมาได้
Application รับผิดชอบเช็คว่า Commit สำเร็จหรือไม่